import time
count = 0
my_time = int(input("Enter the time in seconds: "))

for x in reversed(range(0,my_time+1)):
#    print(x) the problem with this thing is that is just a seconds timer
    seconds = x % 60
    minutes = (x//60)%60
    hours = (x//3600)%24
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print("TIME'S UP!")