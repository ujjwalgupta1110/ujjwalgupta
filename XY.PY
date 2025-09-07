L = [1,2,3,4,5]
for i in range(0,len(L)//2):
    other = len(L) - i - 1
    temp = L[i]
    L[i] = L[other]
    L[other] = temp
print(L)

import random
Jackpot = random.randint(1,20)
guess = int(input("Chal guess kar: "))

counter = 0
while guess != Jackpot:
    if guess < Jackpot:
        print("Aur Bada Soch Bhai")
    else:
        print("Aur Chota Soch Bhai")
    guess = int(input("Chal guess kar: ")) 
    counter+=1  
print("Congrats Bhai, Tune sahi guess kiya!") 
print("Bhai, Tune",counter,"baar try kiya")



