store = "No Frills"
item = "Apples"
price = 1123
quantity = 12
subtotal = price * quantity
tax = subtotal * 0.13
total = tax + subtotal


#  f string was used in the first print statement to include the values of 'store' and 'item' directly within the string. 
print(f"At {store} I bought some {item}.")
# this line uses string concatenation to combine the string "They sold for $" with the value of 'price' converted to a string, and then adds " each." to the end.
print("They sold for $" + str(price) + " each.")
# dot format method was used in the third print statement to insert the value of 'quantity' into the string at the placeholder {}.
print("I wanted to purchase {} of them.".format(quantity))
# f string was used in the fourth print statement to include the values of 'subtotal' and 'tax' directly within the string, formatted to two decimal places.
print(f"""The subtotal was ${subtotal:.2f} and the tax was ${tax:.2f}. 
Which wasn't bad all all.""")
print(f"The total price, with tax included, was ${total:.2f}.")
#the f string is not included in the last print statement, so it will not evaluate the variable 'total' and will instead print the string "${total}" literally. To fix this, you can use an f-string or format method to include the value of 'total' in the output. For example:
