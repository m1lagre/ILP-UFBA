#Metodo Alternativo

N = int(input())
U = list(map(int, input().split()))
V = list(map(int, input().split()))
D = list(map(int, input().split()))
s = 0
soma = list()

for n in range (N):
    s += U[n] + V[n]
    soma.append(s)
    s = 0

if D == soma: print ('OK')
else: print ('NOPE :(')