# they are nested list

fruits = ["apple", "orange","banana","coconut"]
vegetables = ["celery","carrots","potatoes"]
meats = ["chicken","fish","turkey"]

groceries = [fruits, vegetables, meats]

print(groceries[0]) # this'll just print the whole row
print(groceries[0][0]) # this'll give the element

for collection in groceries: # one for loop only iterates over rows
    print(collection)

for collection in groceries: # prints each element
    for element in collection:
        print(element)

for collection in groceries: # prints each element
    for element in collection:
        print(element, end=" ")
    print()