print("TWO QUESTIONS!")
print("Think of an object, and I'll try to guess it.")

answer1 = input("Question 1) Is it animal, vegetable, or mineral?\n> ")


\
if answer1 == "animal":
    answer2 = input("Question 2) Is it bigger than a breadbox?\n> ")

    if answer2 == "yes":
        print("My guess is that you are thinking of a moose.")
    else:
        print("My guess is that you are thinking of a squirrel.")

elif answer1 == "vegetable":
    answer2 = input("Question 2) Is it bigger than a breadbox?\n> ")

    if answer2 == "yes":
        print("You're thinking of a watermelon!")
    else:
        print("You're thinking of a carrot.")

else:
    answer2 = input("Question 2) Is it bigger than a breadbox?\n> ")

    if answer2 == "yes":
        print("My guess is that you are thinking of a Camaro.")
    else:
        print("My guess is that you are thinking of a paper clip.")