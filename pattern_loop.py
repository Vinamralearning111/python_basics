# making pattern with a loop - triangle pattern

altitude = int(input("Enter the height of triangle: "))
count = 1
for j in range(0,altitude):
    max_star = 1+2*altitude
    initial_space = max_star//2
    number_of_spaces = initial_space-count
    count += 1
    print(" "*number_of_spaces,end="")
    number_of_stars= 1+(2*j)
    print("*"*number_of_stars)