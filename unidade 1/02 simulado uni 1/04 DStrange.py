HF = ''
HDF = ''
HA = ''
Venceu = False

while HF != 'FIM' and HDF != 'FIM' and HA != 'FIM':
    HF, HDF, HA = input().split()
    if HF == 'NAO' and HDF == 'SIM' and HA == 'NAO': Venceu = True

    

if Venceu == True:  print ('VITORIA')
else: print ('DERROTA')