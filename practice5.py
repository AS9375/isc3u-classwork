# a set of numbers all stored in one variable
# each word in the list
# a command to add on to behind of a list
# each part of a lists but assigned value to that part
# a section of multiple parts all together in a list
# short answer


# 1
# list = []

# for i in range(0,10,2):
#     list.append(i)

# print(list)

# 2
# friends[1]

# 3
# numbers[-2:]
# what is the second way to get this done

# 4 numbers[1:3]

# 5. words[-3:]

# writing code practice
# words = []




# for i in range(1000):
#     word = input(f"Enter your {i} word")
#     words.append(word)



# search = input("What word would you like to  search for?")
# if search in words:
#         print(words.index(search))
# else:
#         print("not found")

# numbers = input("Enter numbers separated by space").split()

# list = []
# for i in range(len(numbers)):
#     list.append(int(numbers[i]))

# print (list)
# numbers = [1, 2,-3, 4,-5]
# found = []

# for i in range(len(numbers)):
#     if numbers[i] < 0:
#         found.append(i)

# print(f"index values {found}")

# animals = ("monkey bat cat dog").split()

# for i in range(len(animals)):
#     print (animals[i])

# numbers = ("65, 75, 32, 22").split(", ")

# for i in range(len(numbers)):
#     numbers[i] = int(numbers[i])
#     print (f"{i}:{numbers[i]}")

# numbers = ("65, 75, 32, 22").split(", ")

# for i in range(len(numbers)):
#     numbers[i] = int(numbers[i])
#     print(f"{i}:{numbers[i]}")

# text = "one,two,three,four"
# numbers = text.split(",")

# for i in range(len(numbers)):
#   if numbers[i] == "zero":
#     numbers[i] = 0
#   elif numbers[i] == "one":
#     numbers[i] = 1
#   elif numbers[i] == "two":
#     numbers[i] = 2
#   elif numbers[i] == "three":
#     numbers[i] = 3
#   elif numbers[i] == "four":
#     numbers[i] = 4
#   elif numbers[i] == "five":
#     numbers[i] = 5

# print(numbers)

# results = input("Enter W or L or T").upper().split()
# points = []


# for i in range(len(results)):
#     if results[i] == "W":
#         points.append(2)
#     if results[i] == "L":
#         points.append(0)
#     if results[i] == "T":
#         points.append(1)

# print (points) 

locations = ("x:3,x:6,x:14,x:22").split("x:")

for i in range(len(locations)):
    locations[i] = int(locations[i])

    
print (locations)
