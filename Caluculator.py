def addition(a,b):
    print(a+b)
def subtraction(a,b):
    print(a-b)
def multiplication(a,b):
    print(a*b)
def division(a,b):
    if b==0:
        print("Division by 0 not possible")
    else:
        print(a/b)

while True:
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")

    choice=int(input("Enter choice:"))
    if choice > 5 or choice < 1:
        print("Choice not available")
        continue
    elif choice== 5:
        print("Exiting...")
        break    
    a=int(input("Enter first number:"))
    b=int(input("Enter second number:"))

    if choice==1:
        addition(a,b)
    elif choice==2:
        subtraction(a,b)
    elif choice==3:
        multiplication(a,b)
    elif choice==4:
        division(a,b)
    

