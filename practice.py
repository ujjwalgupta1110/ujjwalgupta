#fibonacci seires up to n terms 
def fib(n):
    a,b = 0,1
    series = []
    for i in range(n):
        series.append(a)
        a,b = b, a+b
    return series
print(fib(10))

def fibo(n):
    if n == 0:
        return [0]
    elif n == 1:
        return [0,1]
    else:
        return  fibo(n-1) + [fibo(n-1)[-1] + fibo(n-1)[-2]]
print(fibo(10))

#check if a no is prime  or not
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True
print(is_prime(7))    

#reverse a no
num = int(input("Enter a number: "))
reversed_num = 0
while num > 0:
    digit = num%10
    reversed_num = reversed_num*10 + digit
    num = num // 10
print(reversed_num)

def reverse(n):
    if n < 10:
        return n
    else:
        return int(str(n%10) + str(reverse(n//10)))
print(reverse(1234))

#factorial of a no 
def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n*fact(n-1)
print(fact(5))


#factorial of a no using loop
def factorial(n):
    result = 1
    for i in range(2, n+1):
        result *= i
    return result
print(factorial(5))

#check if a no is palindrome or not
num = int(input("Enter a number: "))
if num == reverse(num):
    print(num, "is a palindrome")
else:
    print(num, "is not a palindrome")    

def is_palindrome(n):
    if n == reverse(n):
        return True
    else:
        return False 
print(is_palindrome(121))   

#multiplication table of a given no
def is_table(n):
    for i in range(1,11):
        print(n,"x",i,"=", n*i)
is_table(5)

#find the HCF and LCM of two numbers
def hcf(a, b):
    while b != 0:
        a, b = b, a % b
    return a

print(hcf(12, 18))  # 6
print(hcf(100, 75)) # 25

#for LCM we can use the formula LCM(a, b) * HCF(a, b) = a * b



num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

if num1>num2:
    mn = num2
else:
    mn = num1
    for i in range(1, mn+1):
        if num1%i == 0 and num2%i == 0:
            hcf = i
print("HCF of", num1, "and", num2, "is", hcf)

