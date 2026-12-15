import random
numbers = []

for i in range(1000):
    numbers.append(random.randint(10,99))

for index in range(1000):
    print (f"  {numbers[index]}")
    



