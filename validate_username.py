username = input("Please enter your username: ")

if len(username) < 3:
    print("Username is too short")
elif len(username) > 20:
    print("Username is too long")
elif not username.isalpha():
    print("Your username cannot have number")
elif not username.find(" ") == -1:
    print("Your username cannot have space")
else:
    print("Username is valid")