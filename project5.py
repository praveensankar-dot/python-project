#rock paper and scissors
import random
options=["rock","paper","scissors"]
running=True
while running:
    player=None
    while player not in options:
        player=input("rock, paper, scissors? ").lower()
    computer=random.choice(options)
    print(f"computer: {computer}")
    print(f"player: {player}")
    if player == computer:
        print("it's a tie!")
    elif player == "rock":
        if computer == "paper":
            print("you lose!")
        else:
            print("you win!")
    elif player == "paper":
        if computer == "scissors":
            print("you lose!")
        else:
            print("you win!")
    elif player == "scissors":
        if computer == "rock":
            print("you lose!")
        else:
            print("you win!")
    play_again=input("play again? (y/n) ").lower()
    if play_again != "y":
        running=False
    print("thanks for playing!")    