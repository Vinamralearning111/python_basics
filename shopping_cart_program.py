# Shopping cart program

foods = []
prices = []
total = 0

while True:
    food = input("Enter the food (q to quit): ")
    if food.lower() == "q":
        break
    else:
        price = float(input(f"Price of the {food}: "))
        foods.append(food)
        prices.append(price)

for price in prices:
    total += price

for food in foods:
    print(food, end=" ")
print()
print(f"This is the total amount {total}")
