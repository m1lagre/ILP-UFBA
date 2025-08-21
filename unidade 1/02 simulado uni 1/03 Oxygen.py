X, Y= map(int, input().split())

TotDif = (Y*9)
Falta = 0

if TotDif < X:
    print ('Precisa de mais difusores!') 
    while TotDif < X:
        TotDif += 9
        Falta += 1
    print (Falta)
else: print ('Lar doce lar.')