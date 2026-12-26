# if - do something when this condition is met
# Else do something else

age = int(input("Enter your age: "))

# Basic form of decision making
if age >= 18:
    print("You are old enough to vote")
else:
    print("You are not old enough to vote")

# This is an elif ladder it goes on till condition is met and the whole ladder is skipped
# Oder matters in elif ladder
if age >= 18:
    print("you are old enough to sign in")
elif age < 0:
    print ("Enter a valid age")
else:
    print("you are not old enough to sign in")
