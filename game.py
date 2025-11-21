import tkinter as tk
import random

# Choices for the game
choices = ["Rock", "Paper", "Scissors"]


def play(choice):
    """Handle one round of Rock–Paper–Scissors."""
    computer = random.choice(choices)

    # Build a clearer multi-line message
    result_text = f"You chose: {choice}\nComputer chose: {computer}\n\n"

    if choice == computer:
        result_text += "🟡 It's a draw!"
    elif (choice == "Rock" and computer == "Scissors") or \
         (choice == "Paper" and computer == "Rock") or \
         (choice == "Scissors" and computer == "Paper"):
        result_text += "🟢 You win! 🎉"
    else:
        result_text += "🔴 You lose!"

    result_label.config(text=result_text)


def reset_result():
    """Clear the result text."""
    result_label.config(text="Make your move to start the game.")


# ---- GUI SETUP ----

# Main window
window = tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("420x300")        # Made slightly taller for new button
window.resizable(False, False)    # Fixed size (optional)

# Main frame for padding
main_frame = tk.Frame(window, padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

# Title
title_label = tk.Label(
    main_frame,
    text="Rock Paper Scissors",
    font=("Segoe UI", 16, "bold")
)
title_label.pack(pady=(0, 5))

# Subtitle / instructions
subtitle_label = tk.Label(
    main_frame,
    text="Click a button to choose your move:",
    font=("Segoe UI", 11)
)
subtitle_label.pack(pady=(0, 10))

# Buttons in a horizontal row
buttons_frame = tk.Frame(main_frame)
buttons_frame.pack(pady=5)

for c in choices:
    btn = tk.Button(
        buttons_frame,
        text=c,
        width=10,
        font=("Segoe UI", 11),
        command=lambda choice=c: play(choice)
    )
    btn.pack(side="left", padx=5)

# Result area inside its own frame
result_frame = tk.LabelFrame(
    main_frame,
    text="Result",
    font=("Segoe UI", 10, "bold"),
    padx=10,
    pady=10
)
result_frame.pack(fill="both", expand=True, pady=(15, 0))

result_label = tk.Label(
    result_frame,
    text="Make your move to start the game.",
    font=("Segoe UI", 11),
    justify="left",
    anchor="nw"
)
result_label.pack(fill="both", expand=True)

# ---- RESET BUTTON ----
reset_button = tk.Button(
    main_frame,
    text="Reset Result",
    font=("Segoe UI", 11),
    command=reset_result
)
reset_button.pack(pady=(10, 0))

# Start the GUI event loop
window.mainloop()


