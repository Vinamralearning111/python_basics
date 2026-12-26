# input() - A function that prompts the user to enter data
# returns the entered data as strings

input() # just took the input, it is not being saved anywhere

name = input("What is your name? : ")
print(f"Hello, {name}")

age = input("What is your age? : ")
# age = age + 1 the input is as strings so type error
age = int(age)
print(f"You are {age} years old")



