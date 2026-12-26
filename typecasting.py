# Typecasting - converting one variable type to another through implicit/explicit type casting
# str(), int(), float(), bool()

name = "Vinamra Jain"
age = 20
gpa = 3.36
is_student = True

# gpa from float to int

gpa = str(gpa)
print(type(gpa))

# age from int to string

age = str(age)
# age += 1 - this gives type error
print(type(age))

# string to bool is interesting

name = bool(name)
print(type(name))
# gives true if not empty string
# user input is always in string





