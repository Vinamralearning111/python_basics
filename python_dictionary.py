# dictionary - a collection of {key:value} pairs
#              ordered and changeable. No duplicates

capitals_try = {"USA":"Washington D.C.",
            "USA":"A"} # Trying no duplicates in dictionary

print(capitals_try) # Only the latest value of the key gets shown

capitals = {"USA":"Washington D.C.",
            "India":"New Delhi",
            "China":"Beijing",
            "Russia":"Moscow"}

print(dir(capitals))
print(help(capitals))
print(capitals.get("India")) # Gets the value of the Key which is changeable
capitals["India"]="Delhi"
print(capitals)

# How to iterate through dictionary
for capital in capitals:
    print(capital)
    print(capitals[capital])

# If something is not in the dictionary
if capitals.get("Japan"):
    print("That capital exits")
else:
    print("That capital doesn't exits")

capitals.update({"Germany":"Berlin"})

print(capitals)

capitals.pop("China")

print(capitals)

capitals.popitem() # pops the latest entry

keys = capitals.keys()

print(keys)

for key in capitals.keys():
    print(key)

values = capitals.values()

print(values)

items = capitals.items() # returns list of tuples with key and value

for key,values in capitals.items():
    print(f"{key}:{values}")

print(items)

capitals.clear() # clears the whole dictionary

