# count = 55

# while count <= 100:
#     print (count)
#     count += 2


# for play in range (55,101, 2):
#     print (play)

# times = 100
# count = 1
# sum = 0

# while count <= times:
#     num = float(input("Enter a number:"))
#     sum = sum + num
#     count += 1

# average = sum // times
# print(average)

print("""Welcome to the Genetics Editing System (GES)
Please use irresponsibly""")

sequence = input("Enter genetic sequence (letters a-g only): ")
edited = ""
modifications = 0

for letter in sequence:
    if letter == "c":
        edited += "f"
        modifications += 1
    elif letter == "b":
        edited += "ag"
        modifications += 1
    else:
        edited += letter

print(edited)
print(modifications)