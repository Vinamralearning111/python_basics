# Python Compound Interest Calculator
import math

principle = float(input("Enter the principle amount: "))
while not principle > 0:
    print("Amount should be positive")
    principle = int(input("Enter the principle amount: "))

rate = int(input("Enter the interest rate: "))
while not rate > 0:
    print("Interest Rate should be positive")
    rate = int(input("Enter the interest rate: "))

time = int(input("Enter the time (Years): "))
while not time > 0:
    print("Time of years not valid")
    time = int(input("Enter the time (Years): "))

total_amount = principle * pow(1 + (rate/100) , time)
print(f"Balance after {time} year/s: {total_amount}")