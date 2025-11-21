import tkinter as tk
import random

choices = ["Rock", "Paper", "Scissors"]

def play(choice):
    computer = random.choice(choices)
    result_text = f"You chose {choice}, computer chose {computer}. "

    if choice == computer:
        result_text += "It's a draw!"
    elif (choice == "Rock" and computer == "Scissors") or \
         (choice == "Paper" and computer == "Rock") or \
         (choice == "Scissors" and computer == "Paper"):
        result_text += "You win!"
    else:
        result_text += "You lose!"

    result_label.config(text=result_text)


# GUI setup
window = tk.Tk()
window.title("Rock Paper Scissors")

label = tk.Label(window, text="Choose your move:")
label.pack()

for choice in choices:
    tk.Button(window, text=choice, command=lambda c=choice: play(c)).pack()

result_label = tk.Label(window, text="")
result_label.pack()

window.mainloop()

