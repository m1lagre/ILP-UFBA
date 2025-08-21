PA, PB, G1, G2 = map(float, input().split())
PA = int(PA)
PB = int(PB)
anos = 0

while PA <= PB :
    aumentoA = (PA*(G1/100))
    PA += int(aumentoA)
    aumentoB = (PB*(G2/100))
    PB += int(aumentoB)
    anos += 1
    if anos > 100: break

if anos > 100 : print ('Mais de 1 seculo.')
elif 1 < anos <= 100: print (f'{anos} anos.')
elif anos <= 1: print (f'{anos} ano.')