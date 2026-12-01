import random


def game(player, computer):
    if player == computer:
        return "It's a Tie !!"

    if (player == "rock" and computer == "scissors") or \
       (player == "paper" and computer == "rock") or \
       (player == "scissors" and computer == "paper"):
        return "Player Wins"

    return "Computer Wins"


while True:
    print("\nWelcome to Rock Paper Scissors!")
    print("Type 'exit' to quit the game.")

    player_choice = input(
        "Enter your choice from {rock, paper, scissors}: "
    ).lower()

    if player_choice == "exit":
        print("GoodBye!")
        break

    if player_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Try again...")
        continue

    # Computer randomly selects a choice
    computer_choice = random.choice(["rock", "paper", "scissors"])

    print("Computer chose:", computer_choice)

    # Determine the winner
    print(game(player_choice, computer_choice))