#program to make a simple calculator
#a simple caalculater program
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b == 0:
        return "Error: Division by zero"
    else:
        return a/b
def squa(a):
    return a*a
def squareroot(a):
    if a < 0:
        return "Error: Negative number"
    else:
        return a**0.5
def percent(a,b):
    return (a/b)*100

print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Square")
print("6. Square Root")
choice = input("Enter choice(1/2/3/4/5/6): ")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if choice == '1':
    print(num1,"+",num2,"=", add(num1,num2))
elif choice == '2':
    print(num1,"-",num2,"=", sub(num1,num2))  
elif choice == '3':
    print(num1,"*",num2,"=", mul(num1,num2))
elif choice == '4': 
    print(num1,"/",num2,"=", div(num1,num2))
elif choice == '5':
    print(num1,"^2 =", squa(num1))
elif choice == '6':
    print("sqrt(",num1,") =", squareroot(num1))
else:
    print("Invalid input") 


