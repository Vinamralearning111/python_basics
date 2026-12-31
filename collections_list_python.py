# collection - single variable used to store multiple values
# list - [] ordered and changeable. Duplicates OK
# set - {} unordered and immutable, but Add/Remove OK. NO duplicates
# tuple - () ordered and unchangeable. Duplicates OK. Faster

fruits = ["apple", "orange", "banana", "coconut"]

print(len(fruits))

print(fruits[0])

for fruit in fruits:
    print(fruit)

print("apple" in fruits) # returns and prints a boolean value

fruits[0] = "pineapple" # overwritten the 0th index value

print("apple" in fruits)

fruits.append("apple") # adds the element to the list from the end

print(fruits)

fruits.remove("pineapple")

print(fruits)

fruits.insert(0,"pineapple")

print(fruits)

fruits.reverse() # reverses the order

print(fruits)

fruits.sort() # sorts alphabetically

print(fruits)

fruits.pop() # pops the last element

fruits.reverse() # reverses the order

print(fruits)

print(fruits.index("apple"))

print(fruits.count("apple"))

fruits.clear()

print(fruits)