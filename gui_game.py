# gui_game.py
import tkinter as tk
import random

def play():
    state = random.choice([0, 1])
    guess = int(entry.get())
    
    if guess == state:
        result_label.config(text="Correct!")
    else:
        result_label.config(text=f"Wrong! It was {state}")

root = tk.Tk()
root.title("Quantum Guess Game")

tk.Label(root, text="Guess 0 or 1").pack()
entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Submit", command=play).pack()
result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
