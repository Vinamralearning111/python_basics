#weight convertor
weight = float(input("Enter your weight:"))
unit = input("Kilograms or Pounds? (K or L): ")

if unit == "K":
    weight = weight * 2.205
    unit = "Pounds"
elif unit == "L":
    weight = weight/2.205
    unit = "Kilograms"
else:
    print("Please enter either K or L")

print("Your weight is", weight, f"{unit}")