groceries = [("apple","orange","banana","coconut"),
             ("celery","carrots","potatoes"),
             ("chicken","fish","turkey")]

for collection in groceries: # prints each element
    for element in collection:
        print(element)

for collection in groceries: # prints each element
    for element in collection:
        print(element, end=" ")
    print()

groceries = [{"apple","orange","banana","coconut"},
             {"celery","carrots","potatoes"},
             {"chicken","fish","turkey"}]

for collection in groceries: # prints each element
    for element in collection:
        print(element)

for collection in groceries: # prints each element
    for element in collection:
        print(element, end=" ")
    print()