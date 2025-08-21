from math import fabs

Tab = []
Gobbals = 0
Amin, Amax = map(int, input().split())

L, C= map(int, input().split())


for i in range (L):
    add = list(input().split())
    Tab.append(add)

def LocalizaCra ():
    for l in range (L):
        for c in range (C):
            if Tab[l][c] == "C":
                return (l, c)
            

PosL, PosC = LocalizaCra()


def VerifDistancia(L, C):
    if fabs((PosL-L)) + fabs((PosC-C)) >= Amin and fabs((PosL-L)) + fabs((PosC-C)) <= Amax:return (1)
    else: return (0)
    


for l in range (L):
    for c in range (C):
        if Tab[l][c] == "G":
            Gobbals += VerifDistancia(l, c)

print (Gobbals)