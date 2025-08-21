matriz = []
pecas = 0

for i in range (0, 7):
    linha = list(map(int, input().split()))
    matriz.append (linha)

for l in range (0, 7):
    for c in range (0, 7):
        if l>=c and matriz[l][c] == 1: pecas += 1

print (pecas)