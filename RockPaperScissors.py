import random

def play_game():
    choices = ["rock", "paper", "scissors"]
    computer = random.choice(choices)

    user = input("Enter your choice (rock/paper/scissors): ").lower()

    print(f"\nYou chose: {user}")
    print(f"Computer chose: {computer}")

    if user == computer:
        print("It's a Tie!")

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You Win!")

    elif user in choices:
        print("You Lose!")

    else:
        print("Invalid choice. Please enter rock, paper, or scissors.")

play_game()