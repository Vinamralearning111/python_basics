# collection - single variable used to store multiple values
# list - [] ordered and changeable. Duplicates OK
# set - {} unordered and immutable, but Add/Remove OK. NO duplicates
# tuple - () ordered and unchangeable. Duplicates OK. Faster

fruits = ("apple","orange","banana","coconut") # Ordered and unchangeable

print(dir(fruits))
print(help(fruits))
print(len(fruits))
print("pineapple" in fruits)

print(fruits.index("apple"))
print(fruits.count("coconut"))