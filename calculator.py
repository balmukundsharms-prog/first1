import math
n1=int(input("Enter first number: "))
print("1.+\n2.-\n3.*\n4. /\n5.%\n6.^")
choice=int(input("Choose number respective to desired operation:  "))
match choice:
    case 1:
        n2=int(input("Enter second number: "))
        
        print(n1+n2)
    case 2:
        n2=int(input("Enter second number: "))
        result=n1-n2
    case 3:
        n2=int(input("Enter second number: "))
        result=n1*n2
    case 4:
        n2=int(input("Enter second number: "))
        result=n1/n2
    case 5: 
        n2=int(input("Enter second number: "))
        result=n1%n2
    case 6:
        n2=int(input("Enter second number: "))
        result=pow(n1,n2)
    case __:
        result="Enter an operator from given options"       
print(result)   
        

        
        
        