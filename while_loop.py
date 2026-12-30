# while loop - execute some code while some condition is true

name = input("Enter your name: ")

if name == "":
    print("Please enter your name: ")
else:
    print(f"Your name is {name}")

age = int(input("Enter your age: "))

while age <= 0:
    print("Age cannot be less than zero")
    age = int(input("Enter your age: "))

print(f"Your age is {age}")

food = input("Enter your food (q to quit): ")

while not food=="q":
    print(f"Your food is {food}")
    food = input("Enter your food (q to quit): ")

print("bye")

num = int(input("Enter a number between 1-10: "))

while not num > 1 and num < 10:
    print("Enter a Valid Number")
    num = int(input("Enter a number between 1-10: "))

print(f"This is your number: {num}")