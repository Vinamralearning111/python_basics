# Concessions stand  program

menu = {"pizza":3.00,
        "nachos":4.50,
        "popcorn":6.00,
        "fries":2.50,
        "chips":1.00,
        "pretzel":3.50,
        "soda":3.00,
        "lemonade":4.25}

cart = []
total = 0

print("----------MENU----------")
for key,value in menu.items():
    print(f"{key:10}:{value:.2f}")
print("------------------------")

while True:
    food = input("Select an item (q to quit): ")
    if food.lower() == "q":
        break
    else:
        cart.append((food,menu.get(food)))
        total += menu.get(food)

print("This is the cart")
for show,value in cart:
    print(show)
print(f"This is the total: {total}")