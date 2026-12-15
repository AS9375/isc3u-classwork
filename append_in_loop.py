
# appending using loop
# add numbers to a list - you can append the numbers to a specific list
# range  - a FOR loop then variable IN range till whatever. format start, end , skip numbers by
# input for users numbers
numbers = []
sum = 0
for n in range (3):
    x = int(input("Enter a number:"))
    numbers.append(x)
    sum += x

print (numbers)
print (f"The sum of the numbers are {sum}")