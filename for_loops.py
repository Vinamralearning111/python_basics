# for loops - execute a block of code a fixed number of times.
#             used for iteration over a range, string, sequence, etc

for x in range(1,11): # range starts with closed interval and after that is open interval
    print(x)

for x in reversed(range(1,11)):
    print(x)

for x in range(1,11,2):
    print(x)

for x in range(1,11,2):
    if x == 3:
        break
    else:
        print(x)

for x in range(1,11,2):
    if x == 3:
        pass
    else:
        print(x)

for x in range(1,11,2):
    if x == 3:
        continue
    else:
        print(x)

