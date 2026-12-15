import random

number = []

for i in range(10):
    number.append(random.randint(1,100))
    print(f"Slot {i} contains a {number[i]}")