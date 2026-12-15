print(" Welcome to my Shopping cost Calculator!!")

def main():
    price = int(input("What is the price?"))
    quantity = int(input("What is the quantity?"))
    subtotal_v = subtotal(price,quantity)
    withtax = add_tax(subtotal_v)
    print(f"Your final cost is {withtax}")

def subtotal(a,b):
    return a * b    

def add_tax(amount):
    return amount * 1.13

if __name__ == "__main__":
    main()