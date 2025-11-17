import tkinter as tk
import random

CHOICES = ["Rock", "Paper", "Scissors"]

def play(user_choice):
    computer_choice = random.choice(CHOICES)
    result = get_result(user_choice, computer_choice)
    user_label.config(text=f"You: {user_choice}")
    comp_label.config(text=f"Computer: {computer_choice}")
    result_label.config(text=result)

def get_result(user, comp):
    if user == comp:
        return "It's a tie!"
    wins = {
        "Rock": "Scissors",
        "Paper": "Rock",
        "Scissors": "Paper"
    }
    return "You win!" if wins[user] == comp else "You lose!"

# GUI setup
root = tk.Tk()
root.title("Rock, Paper, Scissors")
root.resizable(False, False)

title = tk.Label(root, text="Rock, Paper, Scissors", font=("Helvetica", 18, "bold"))
title.pack(pady=10)

buttons_frame = tk.Frame(root)
buttons_frame.pack(pady=10)

for choice in CHOICES:
    tk.Button(
        buttons_frame,
        text=choice,
        width=12,
        font=("Helvetica", 12),
        command=lambda c=choice: play(c)
    ).pack(side=tk.LEFT, padx=5)

status_frame = tk.Frame(root)
status_frame.pack(pady=10)

user_label = tk.Label(status_frame, text="You: -", font=("Helvetica", 12))
user_label.pack()

comp_label = tk.Label(status_frame, text="Computer: -", font=("Helvetica", 12))
comp_label.pack()

result_label = tk.Label(root, text="", font=("Helvetica", 14, "bold"))
result_label.pack(pady=10)

reset_button = tk.Button(root, text="Reset", command=lambda: reset())
reset_button.pack(pady=5)

def reset():
    user_label.config(text="You: -")
    comp_label.config(text="Computer: -")
    result_label.config(text="")

root.mainloop()


