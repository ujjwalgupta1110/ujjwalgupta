#Extraction of digits from a larger number using loop
n = 5873798983976472291987656910973863
num = n
while num>0:
    last_digit = num % 10
    print(last_digit)
    num = num // 10

#count the digits in a number
n= 58737989839764722919876569109738633
num = n 
count = 0 
while num > 0:
    count += 1
    num = num//10
print("Total number of digits in the nuumber is :", count)

height = int(input("Enter the hieght: "))
base = int(input("Enter the base: "))
hypotenuse = (height**2 + base**2)**0.5
print("The hypotenuse of the triangle is :", hypotenuse)