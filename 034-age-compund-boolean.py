name = input("What is your name?")
age = int(input("How old are you in years?"))

if age <16:
    print("You cant drive")
if age >=16 and age <=17:
    print("You can drive but not vote")
if age >=18 and age <=24:
    print("You can vote but not rent a car")
if age >=25:
    print("You can do anything you want")



