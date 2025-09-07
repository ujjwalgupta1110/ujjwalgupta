def greet(name):
    return "Hello, " + name + "!"
print(greet("Ujjwal"))

def square(num):
    return num*num
print(square(5))

def sum(num1, num2):
    return num1 + num2
print(sum(2,2.3))

def even_odd(num):
    if num%2 ==0:
        return "Even"
    else:
        return "Odd"
print(even_odd(7))

def len_string(s):
    count = 0
    for char in s:
        count += 1
    return count
print(len_string("ujjwal"))

def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(0))


def is_palindrome(s):
    if s == s[::-1]:
        return "Palindrome"
    else:
        return "Not a Palindrome"
print(is_palindrome("mice"))
print(is_palindrome("123321"))

def is_palindrome(num):
    original_num = num
    reversed_num = 0
    while num > 0:
        last_digit = num % 10
        reversed_num = reversed_num*10 + last_digit
        num = num//10

    if original_num == reversed_num:
            return "YES, it's Palindrome"
    else:
            return "NO, not a Palindrome"
print(is_palindrome(1234554321))
print(is_palindrome(1234321))

def max_in_list(list):
    max_num = list[0]
    for num in list:
        if num > max_num:
            max_num = num
    return max_num
print(max_in_list([1,2,3,4,5,-6,-7,9]))  



#table of 2

count = 1
while count <11:
    print("2 x", count, "=", 2*count)
    count +=1


for count in range(1,11):
        print("2 x", count, "=", 2*count)



# 
# rows = int(input("Enter number of rows: "))
# for i in range(1, rows+1):
#      for j in range(1, i+1):
#           print("*", end="")
#      print("") 

#fibonacci series
   
def fib(n):
     a = 0
     b = 1
     print(0)
     print(1)
     for i in range(2,n):
          c = a+b
          print(c)
          a = b
          b = c
fib(10)


#count vowels in a string
def count_vowels(s):
     count = 0
     for char in s:
          if char in "aeiouAEIOU":
               count += 1
     return count
print(count_vowels("Ujjwal Gupta"))

#prime number check
def is_prime(m):
     if m <= 1:
          return "Not a prime number"
     for i in range(2, int(m**0.5)+1):
          return "Not a prime number"
     if m%i == 0:
        return "Not a prime number"
     else:
          return "It is a prime number"
print(is_prime(29))
   
# reverse words
def reverse_words(s):
     s = s.strip()
     words = s.split()
     reversed_words = words[::-1]
     return " ".join(reversed_words)
print(reverse_words(" Hyy , i am Ujjwal Gupta   "))

#unique elements in a list
def unique_elements(list):
     unique_list = []
     for item in list:
          if item not in unique_list:
               unique_list.append(item)
     return unique_list
print(unique_elements([1,2,2,3,4,4,5,5,6,7,8,8,9]))

import module

num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))

print("Addition", module.add(num1, num2))
print("Subtraction", module.sub(num1, num2))
print("Multiplication", module.mul(num1, num2))
print("Division", module.div(num1, num2))