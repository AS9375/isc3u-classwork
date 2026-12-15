print("Type in a message, and I'll dipslay it five times")

message = input("Message:")
print()
times = int(input("number of times you would like to print this message"))

n = 0
while n <= times:
    print(f"{n}{message}")
    n = n + 1
# when i remove the number plus one it is a never ending loop.This is becuase n is staying the same value thorughout the whole loop and the bolewna is alwasy true
