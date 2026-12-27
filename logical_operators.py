# logical operators = evaluate multiple conditions (or, and, not)
#                     or = at one condition must be true
#                     and = both the conditions should be true
#                     not = opposite of the condition

temp = 25
is_raining = False

if temp > 35 or temp < 0 or is_raining:
    print("The outdoor event is cancelled")
else:
    print("The outdoor event is open")