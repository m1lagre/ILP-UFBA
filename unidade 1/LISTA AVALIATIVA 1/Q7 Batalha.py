E, P = map(int, input().split())
dano = P
N = 0

while dano > 0: 
    E = (E-dano)
    dano -= 1
    N += 1 
    if E <= 0: break

if E > 0: N = 'F'

print (N)
