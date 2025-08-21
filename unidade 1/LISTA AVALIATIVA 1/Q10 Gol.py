z, g = input().split()
d, c = input().split()

if (z == 'e' and d == 'e') or (z == 'd' and d == 'd'): 
    print ('Driblado') 
    if g != c : print ('...e o goleiro pega')
    else: print ('Gol')

if z != d: 
    print ('Bloqueado') 