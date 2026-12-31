# collection - single variable used to store multiple values
# list - [] ordered and changeable. Duplicates OK
# set - {} unordered and immutable, but Add/Remove OK. NO duplicates
# tuple - () ordered and unchangeable. Duplicates OK. Faster

fruits = {"apple","orange","banana","coconut"} # duplicates doesn't survive

# Indexing doesn't work in a set as unordered
print(dir(fruits))
print(help(fruits))
print(len(fruits))
# can add but cannot specify

print("apple" in fruits)#cannot iterate inside set as immutable
fruits.add("pineapple")
print(fruits)
fruits.remove("apple")
print(fruits)
fruits.pop() # this pops a random element
print(fruits)
fruits.clear() # this clears a whole set

print(fruits)