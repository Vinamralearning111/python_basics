import random

options = ("rock","paper","scissors")
player = None
computer = random.choice(options)

while True:
    player = input("Enter rock, paper or scissors : ")
    if player not in options:
        print("Enter a valid input")
        continue
    else:
        if player == computer:
            print("It's a draw")
            break
        elif player == "rock":
            if computer == "paper":
                print("You lost")
                break
            else:
                print("You won")
                break
        elif player == "paper":
            if computer == "scissors":
                print("You lost")
                break
            else:
                print("You won")
                break
        else:
            if computer == "rock":
                print("You lost")
                break
            else:
                print("You won")
                break