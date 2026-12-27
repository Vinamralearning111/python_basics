unit = input("Is this temp in Celsius or Fahrenheit (C/F): ")
temp = float(input("Enter the temperature: "))

if unit == "C":
    temp = temp * 9 / 5 + 32
    unit = "Fahrenheit"
elif unit == "F":
    temp = 5/9(temp-32)
    unit = "Celsius"
else :
    print("Please enter either C or F")

print("Your temperature is", temp, unit)