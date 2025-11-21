import random

choices = ["rock", "paper", "scissors"]

while True:
    player = input("Choose rock, paper, or scissors (or 'quit'): ").lower()
    if player == "quit":
        print("Goodbye!")
        break
    if player not in choices:
        print("Invalid choice.")
        continue

    computer = random.choice(choices)
    print("Computer chose:", computer)

    if player == computer:
        print("It's a draw!\n")
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        print("You win!\n")
    else:
        print("You lose!\n")
