import random

options = ("rock", "paper", "scissors")
running = True

while running:

    player1 = None
    player2 = random.choice(options)

    while player1 not in options:
        player1 = input("Enter a choice (rock, paper, scissors): ")

    print(f"Player1: {player1}")
    print(f"player2: {player2}")

    if player1 == player2:
        print("It's a tie!")
    elif player1 == "rock" and player2 == "scissors":
        print("You win!")
    elif player1 == "paper" and player2 == "rock":
        print("You win!")
    elif player1 == "scissors" and player2 == "paper":
        print("You win!")
    else:
        print("You lose!")

    if not input("Play again? (y/n): ").lower() == "y":
        running = False



print("Thank you for playing La")