import random

def Sorteio():
    return random.randint(0, 60)

for i in range (6):
    print (Sorteio(), end =" ")