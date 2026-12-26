# Exercise 2 Shopping Cart Program

item = input("What item do you want? : ")
price = float(input("What is your price? : "))
quantity = int(input("How many items do you want? : "))
total = price * quantity

print(f"You have bought {quantity} of {item}")
print(f"You have {total} dollars")
