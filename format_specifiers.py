# format specifiers - {value : flags} formats a value based on what flags are inserted

price1 = 3.1415
price2 = -987.65
price3 = 12.34

print(f"Price 1 is {price1: .3f}")
print(f"Price 2 is {price2: .3f}")
print(f"Price 3 is {price3: .3f}")

print(f"Price 1 is {price1: 10}") # This is for each price will have 10 char space
print(f"Price 2 is {price2: 10}")
print(f"Price 3 is {price3: 10}")

print(f"Price 1 is {price1:010}") # This is for each price will have 10 char space and for every space not occupied it'll use 0
print(f"Price 2 is {price2:010}")
print(f"Price 3 is {price3:010}")

print(f"Price 1 is {price1:<10}") # This is for each price being left justify
print(f"Price 2 is {price2:<10}")
print(f"Price 3 is {price3:<10}")

print(f"Price 1 is {price1:>10}") # This is for each price being right justify
print(f"Price 2 is {price2:>10}")
print(f"Price 3 is {price3:>10}")


print(f"Price 1 is {price1:^10}") # This is for each price being central justify
print(f"Price 2 is {price2:^10}")
print(f"Price 3 is {price3:^10}")

print(f"Price 1 is {price1:+}") # This is for each price to show it's sign
print(f"Price 2 is {price2:+}")
print(f"Price 3 is {price3:+}")

print(f"Price 1 is {price1: }") # This is for each price starts equally
print(f"Price 2 is {price2: }")
print(f"Price 3 is {price3: }")

print(f"Price 1 is {price1:,}") # This is for international number system comma separator
print(f"Price 2 is {price2:,}")
print(f"Price 3 is {price3:,}")
