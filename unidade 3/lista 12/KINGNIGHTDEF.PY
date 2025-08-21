def buscar(Lista, K, I, F):
    if  F < I: return False

    M = int((F+I)/2)
    if Lista[M] == K:
        return True
    if Lista[M] > K : return buscar(Lista, K, I, M-1)
    else: return buscar(Lista, K, M+1, F)

Rei = False
X = int(input())
Lista = list(map(int, input().split()))
N = int(input())
Reis = list(map(int, input().split()))

for i in range (N):
    if buscar(Lista, Reis[i], 0, (len(Lista)-1)) == True : Rei = True

if Rei == True: print('Preparem o vidro de dragao!!!')
else: print('E assim termina nossa vigilia')  