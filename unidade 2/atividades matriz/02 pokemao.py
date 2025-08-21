N, M = map(int, input().split())

P = []
Total = 0


for l in range (0, N):
    linha = list(map(int, input().split()))
    P.append (linha)

Type = int(input())

for l in range (0, N):
    for c in range (0, M):
        if P[l][c] == Type : Total += 1

print (f'Ash pegou {Total} pokemon')
