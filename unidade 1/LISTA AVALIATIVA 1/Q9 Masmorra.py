N = int(input())
lvl = 1
m = 0

for i in range (N):
    porta, n = input().split()
    n = int(n)
    if porta == 't': 
        lvl += n
    if porta == 'b':
        lvl -= n
        if lvl < 0 : lvl = 0      
    if porta == 'm': 
        print ('Combate iniciado') 
        if n<=lvl:  print ('VITORIA') ; lvl += 1
        else: 
            print ('Derrota! Fim da aventura') ; break  
    if lvl>=5: print ("Aventura concluida") ; break

if lvl != 5 and n<=lvl: print ('')