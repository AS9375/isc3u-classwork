weight_on_earth = float(input("What is your weight on planet Earth?"))

planet = int(input("""
What planet would you like to fight on. Enter the number
1	Venus
2	Mars	
3	Jupiter	
4	Saturn	
5	Uranus	
6	Neptune	"""))

if planet == 1:
    print(f"Your Weight will be ({weight_on_earth * 0.78})")