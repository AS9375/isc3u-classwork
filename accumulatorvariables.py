# number = 1
# total = 0

# while number <=10:
#     print (number)
#     total += number
#     number += 1

# print (total)

# number = 100
# total = 0

# while number <=200:
#     print(number)
#     total += number
#     number += 1

# total2 = 0

# while number >= 200 and number <= 300:
#     print (number)
#     total2 += number
#     number += 1

# diffrence = total2 - total
# print (diffrence)

# n = 1000
# total = 0

# while n <= 10000:
#     print (n)
#     total += n
#     n += 5

# print (total)

n = 1
total = 0

while n <= 100:
    if n % 5 == 0 and n % 3 != 0:
        total += n
    n += 1

print(total)