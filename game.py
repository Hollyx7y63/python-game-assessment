def play(choice):
    computer = random.choice(choices)

    # Start building the message
    result_text = f"You chose **{choice}**\nComputer chose **{computer}**\n\n"

    if choice == computer:
        result_text += "🟡 It's a draw!"
    elif (choice == "Rock" and computer == "Scissors") or \
         (choice == "Paper" and computer == "Rock") or \
         (choice == "Scissors" and computer == "Paper"):
        result_text += "🟢 You win! 🎉"
    else:
        result_text += "🔴 You lose!"

    result_label.config(text=result_text)


