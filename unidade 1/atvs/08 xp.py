N, XP = input().split()
XPiY, XPiL, XPiA = input().split()

N = int (N)
XP = int (XP)

XPiY  = int(XPiY)
Yoda = (XPiY+(N*XP))

XPiL  = int(XPiL)
Luke = (XPiL+(N*XP))

XPiA  = int(XPiA)
Ahsoka = (XPiA+(N*XP))

print (f'Yoda {Yoda}')
print (f'Luke {Luke}')
print (f'Ahsoka {Ahsoka}')