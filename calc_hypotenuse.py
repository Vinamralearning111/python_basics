import math

height = float(input("Enter the height of triangle: "))
base = float(input("Enter the base of triangle: "))

hypotenuse = math.floor(math.sqrt(pow(height,2)+pow(base,2)))
print(f"Hypotenuse: {hypotenuse}")