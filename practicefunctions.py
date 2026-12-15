#  The diffrence between an argument and a parameter is that and argument sends information to a parameter while on the other hand a parameter is a set variable that is used to store those arguments and run teh functions with that information that the argument has give. 
# we wouuld simply return 42
# returning a value simply sends information back to the main storing inside a variable where the function was called white print jsut straight up displays it. return doesnt always print it i depends on what is done with that vairable thats stores the reutrn Value
# a) 


def hello():
    print("hello")

hello()
 
# b)

def name(name):
   print(f"hello{name}")
name("Ali")

# c)

def add(a,b):
    return a + b

add(6,7)

# d)

def age_verify(age):
    return age > 18

# my teacher did this with us  i dont fully remember it in the morinng and he simplified it alot but this below is my thorugt proccess 

def age_verify(age):
    if age >+ 18:
        print("You can vote")
        return True
    else:
        print("AHHAHAHH YOU CANT VOTTE HAHAH")
        return False

age_verify(92)

# e)


def total(n):
    total = 0
    for num in range(n):
        number = int(input("Enter a number"))
        total += number
    return total



def is_even(n):
    return n % 2 == 0

def is_pass(mark):
    return mark >= 50

def is_negative(n):
    return n < 0