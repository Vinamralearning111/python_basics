# Python number guessing game
import random

lowest_num = 1
highest_num = 100
answer = random.randint(lowest_num, highest_num)
guesses = 0
is_running = True

while is_running:
    guess = input("Enter your guess: ")
    if guess.isdigit():
        guess = int(guess)


        if guess < lowest_num or guess > highest_num:
            print("That number is out of range")
            print(f"Please select a number between {lowest_num} and {highest_num}")
        elif guess < answer:
            print("Too low! Try again!")
            guesses += 1
        elif guess > answer:
            print("Too high! Try again")
            guesses += 1
        else:
            print("Congratulations!!!, You guessed it")
            break
    else:
        print("Enter a valid guess, should be a number")