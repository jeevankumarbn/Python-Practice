def add(a,b):
    return a + b

def sub(a,b):
    return a - b

def mul(a,b):
    return a * b

def menu():
    print("---Simple Calculator for Two Number---")
    print("1.Addition")
    print("2.Substraction")
    print("3.Multiplication")
    print("4.Quit")





while True:
    menu()

    choice = int(input("Enter your choice: "))
    if choice == 4:
        print("QUiting..")
        break
    

    
    elif choice in [1,2,3]:
        a = int(input("Enter the first number: "))
        b = int(input("Enter the second number: "))
        if choice == 1:
            print(add(a,b))

        elif choice == 2:
            print(sub(a,b))

        elif choice == 3:
            print(mul(a,b))

        
            

    else:
        print("Invalid Number.")

