name = input("Enter your name: ")

name_length = len(name)
print(name_length)

finding_index = name.find("a") # first occurrence
print(finding_index)

finding_index_last =name.rfind("a") # last occurrence
print(finding_index_last)

name = name.capitalize()
print(name)

name = name.upper()
print(name)

name = name.lower()
print(name)

result1 = name.isdigit() # If every char is a digit it'll give true
print(result1)

result2 = name.isalpha() # If every char is an alphabet it'll give true
print(result2)

result3 = name.isalnum() # If every char is an alphabet or num it'll give true
print(result3)

result = name.count("a")
print(result)

replaced_result = name.replace("a", "*")
print(replaced_result)