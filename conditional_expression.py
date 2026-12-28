# conditional expression - a one-line shortcut to use if else statement (ternary operator)
#                          print or assign one of the two values based on a condition
#                          X if condition else Y

user_role = "guest"
access_level = "Full Access" if user_role == "admin" else "Limited Access"
print(access_level)