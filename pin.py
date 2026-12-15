PIN = 12345

print("WELCOME TO THE BANK OF GALLO.")
entry = input("ENTER YOUR PIN: ")

while entry != PIN:
    print("INCORRECT PIN. TRY AGAIN.")
    entry = int(input("ENTER YOUR PIN: "))
    #if i comment out the entry = input("ENTER YOUR PIN: ") line, the while loop will run infinitely because the value of entry will never change. The while loop will keep checking the condition entry != PIN, and since entry is never updated, it will always be true, resulting in an infinite loop.


print("PIN ACCEPTED. YOU NOW HAVE ACCESS TO YOUR ACCOUNT.")
# a while loop is similar to an if statement in that it checks a condition
# a while loop is different from an if statement because it will keep running until the condition is met, while an if statement only runs once.

# we would have to input an integer value for the PIN, but input() returns a string. We can convert the input to an integer using int().
