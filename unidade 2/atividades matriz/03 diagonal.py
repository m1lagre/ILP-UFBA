N = int(input())
Op = input()
Matriz = []
Score = 0
Valor = 0

for l in range (0, N):
    dados = list(map(float, input().split()))
    Matriz.append (dados)

if Op == 'S':
    for l in range (0, N):
            for c in range (0, N):
                if c>l : Valor += Matriz[l][c]
    print (f'{Valor:.{2}f}')

elif Op == 'M':
    for l in range (0, N):
            for c in range (0, N):
                if c>l : Valor += Matriz[l][c] ; Score += 1 ; Media = Valor/Score
    print (f'{Media:.{2}f}')