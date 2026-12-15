import random

print("Here comes the dice!")   
rolls = 1

while rolls <= 4:
    die1 = random.randint(1,6)
    die2 = random.randint(1,6)
    total = die1 + die2

    print(f"Roll 1 is {die1}")
    print(f"Roll 2 is {die2}")
    print(f"Your total is {total}")
    rolls = rolls + 1

# started by importing random because we will be using random number
# then printed here comes the dice so that we run and knwo what program this is
# i assigned rolls value and while loop to run when rools is equal to one
# then i asssigned to variabels to dice roll one adn two as if it was two rollsto ad them together
# then prints all of them
# rolls plus one so that the while loop does not repear