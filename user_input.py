print("Enter the followiing information about an item you wish to purchase..")
print()


name = input("The name of the item:")

price = float(input("The price: $"))

quantity = int(input("How many do you want?"))

subtotal = price * quantity
tax = subtotal * 0.13
total = subtotal + tax

print()
print(f"You choose to buy {quantity} {name}.")
print(f"That will come out to ${total}")


#1.     we took an input for the price as a float number and the name that can be any character.
#3.     since the input is before the print statement it wont tell the uset to enter the name of them item. The user will have no clueon what to do
# 4     They are used so that ints are used for things that cant have a decimal and floats are used for things that do have decimal. for example floats can be used for the price.
