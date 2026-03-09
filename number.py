import tkinter as tk
import random

number = random.randint(1,100)

def check_guess():
    guess = int(entry.get())

    if guess < number:
        result.config(text="Too Low!")
    elif guess > number:
        result.config(text="Too High!")
    else:
        result.config(text="Correct! You win 🎉")

root = tk.Tk()
root.title("Number Guessing Game")

label = tk.Label(root,text="Guess a number (1-100)")
label.pack()

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root,text="Check",command=check_guess)
button.pack()

result = tk.Label(root,text="")
result.pack()

root.mainloop()
