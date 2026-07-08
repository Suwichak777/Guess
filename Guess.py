import tkinter as tk
from tkinter import messagebox
import random

answer = random.randint(1, 100)
count = 0

def check():
    global count

    try:
        guess = int(entry.get())
        count += 1

        if guess > answer:
            result.config(text="Too high")
        elif guess < answer:
            result.config(text="Too low")
        else:
            result.config(text=f"Correct! You used {count} attempts")
            messagebox.showinfo("Congratulations", f"You guessed correctly in {count} attempts")

    except ValueError:
        messagebox.showwarning("Error", "Type Number")

root = tk.Tk()
root.title("Guess the Number")
root.geometry("300x180")

tk.Label(root, text="Guess the Number (1-100)").pack(pady=10)

entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Guess", command=check).pack(pady=10)

result = tk.Label(root, text="")
result.pack()

root.mainloop()