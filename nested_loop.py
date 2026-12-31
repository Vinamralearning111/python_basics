# nested loop - A loop within another loop (outer,inner)
#               outer loop:
#                   inner loop:

rows = int(input("Enter the # of rows: "))
column = int(input("Enter the # of column: "))
symbol = input("Enter a symbol to use: ")

for x in range(0,rows):
    for y in range(0,column):
        print(symbol,end="")
    print("")