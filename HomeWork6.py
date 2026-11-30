import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox
# прило + бд 

db_path = Path(__file__).with_name("anketa.db")
db = sqlite3.connect(db_path)

with db:
    db.execute("""
        CREATE TABLE IF NOT EXISTS ankety (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER NOT NULL CHECK (age BETWEEN 0 AND 167),
            gender TEXT NOT NULL
        )
    """)


def send():
    name = entry_name.get().strip()
    age_text = entry_age.get().strip()
    gender = choice.get()

    if not name:
        messagebox.showerror("Ошибка", "Введите имя.")
        return

    try:
        age = int(age_text)
    except ValueError:
        messagebox.showerror("Ошибка", "Введите возраст целым числом.")
        return

    if not 0 <= age <= 120:
        messagebox.showerror("Ошибка", "Возраст должен быть от 0 до 167 лет.")
        return

    try:
        with db:
            db.execute(
                "INSERT INTO ankety (name, age, gender) VALUES (?, ?, ?)",
                (name, age, gender)
            )
    except sqlite3.Error as error:
        messagebox.showerror("ошибка сохранения", str(error))
        return

    result.config(text=f"сохранено: {name}, {age} лет, {gender}")
    messagebox.showinfo("Готово", "Анкета сохранена.")


def show_ankety():
    rows = db.execute(
        "SELECT id, name, age, gender FROM ankety ORDER BY id"
    ).fetchall()

    if not rows:
        messagebox.showinfo("список анкет", "Пока нет сохранённых анкет.")
        return

    lines = []
    for number, name, age, gender in rows:
        lines.append(f"№{number} — {name}, {age} лет, {gender}")

    messagebox.showinfo("Список анкет", "\n".join(lines))


window = tk.Tk()
window.title("Анкета")
window.geometry("567x765")

tk.Label(window, text="Ваше имя:").pack()
entry_name = tk.Entry(window)
entry_name.pack()

tk.Label(window, text="Ваш возраст:").pack()
entry_age = tk.Entry(window)
entry_age.pack()

tk.Label(window, text="Ваш пол:").pack()
choice = tk.StringVar(value="Мужской")

tk.Radiobutton(
    window, text="Мужской", variable=choice, value="Мужской"
).pack()

tk.Radiobutton(
    window, text="Женский", variable=choice, value="Женский"
).pack()

tk.Button(window, text="отправить", command=send).pack(pady=10)
tk.Button(window, text="Показать анкеты", command=show_ankety).pack()

result = tk.Label(window, text="результат:")
result.pack(pady=10)

window.mainloop()
db.close()