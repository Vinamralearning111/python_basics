# Python calculator

operator = input("Please enter your operator: ")
operand1 = float(input("Please enter your operand 1: "))
operand2 = float(input("Please enter your operand 2: "))

if operator == "+":
    print(round(operand1 + operand2,2))
elif operator == "-":
    print(round(operand1 - operand2,2))
elif operator == "*":
    print(round(operand1 * operand2),2) # round (, this tell till which point)
elif operator == "/":
    print(round(operand1 / operand2,2))
else:
    print("Please enter a valid operator")
