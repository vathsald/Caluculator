def addition(a,b):
    return(a+b)
def subtraction(a,b):
    return(a-b)
def multiplication(a,b):
    return(a*b)
def division(a,b):
    if b==0:
        return(None)
    else:
        return(a/b)

while True:
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")

    try:
        choice=int(input("Enter choice:"))
    except:
        print("Invalid choice")
        continue
    if choice > 5 or choice < 1:
        print("Choice not available")
        continue
    elif choice== 5:
        print("Exiting...")
        break    
    try:
        a=int(input("Enter first number:"))
        b=int(input("Enter second number:"))
    except:
        print("Invalid input")
        continue
    if choice==1:
        result=addition(a,b)
        print("Result:",result)
        
    elif choice==2:
        result=subtraction(a,b)
        print("Result:",result)
    elif choice==3:
        result=multiplication(a,b)
        print("Result:",result)
    elif choice==4:
        result=division(a,b)
        if result is None:
            print("Cannit divide by zero")
        else:
            print("Result:",result)  
    while True:
                option=input("Enter operator (+ - * / or exit):")
                if option=="exit":
                    print("Thankyou for using")
                    break
                elif option not in ["+","-","*","/"]:
                    print("Invalid option")
                    continue
                try:
                    c=int(input("Enter the next number:"))
                except:
                    print("Invalid input")
                    continue
                if option=="+":
                    addition(result,c)
                    print("Result:",result)
                    result+=result
                elif option=="-":
                    subtraction(result,c)
                    result+=result
                    print("Result:",result)
                elif option=="*":
                    multiplication(result,c)
                    result+=result
                    print("Result:",result)
                elif option=="/":
                    division(result,c)
                    result+=result
                    print("Result:",result)

               


