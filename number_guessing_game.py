import random

number = random.randrange(1,11)

while True:
    guess = int(input("Im thinking of a number from 1 to 10. What number am I thinking of right now?"))
    if guess == number:
        print("That is SO RIGHT!")
    else:
        print("no its not try again")

