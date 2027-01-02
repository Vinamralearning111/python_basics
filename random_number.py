import random

low = 1
high = 100
options = ("rock","paper","scissors")
cards = ["2","3","4","5","6","7","8"]

number = random.randint(low,high)
print(number)

number = random.random() # gives float random number between 0 and 1
print(number)

option = random.choice(options)
print(option)

random.shuffle(cards)
print(cards)