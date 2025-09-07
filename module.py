def factorial(n):
    if n == 1 or n == 0:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(9))


my_tuple=(1,2,4,2,3,4,5,5,5,5,7,8,9)
print(my_tuple.count(5))
print(my_tuple.index(9))

sample =  "hello how are you?"
print(sample.split())

L = []
for i in sample.split():
    print(i.capitalize())
    L.append(i.capitalize())
print(L)
print(" ".join(L))

sample = "ujjwalguptalu18@gmail.com"
print(sample[:sample.find("lu")])


l = [1,1,2,2,3,3,4,4,5,5]
print(sum(l))
print(list(set(l)))


List = [1,1,2,2,3,3,4,4,5,5]

LIST = []

for i in List:
    if i not in LIST:
        LIST.append(i)
print(LIST)

#aliasing
a = 5
b = a
a = 6
print(b)

import sys
a = 2
b = a
c = b
sys.getrefcount(c)


def add(a, b):
    return (a+b)

def sub(a, b):
    return (a-b)

def mul(a, b):
    return (a*b)

def div(a, b):
    return (a/b)