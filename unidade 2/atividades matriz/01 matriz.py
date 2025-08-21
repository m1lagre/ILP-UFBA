D = int(input())
Matriz = []
soma = 0

for l in range (0, D):
    Info = list(map(int, input().split()))
    Matriz.append (Info)
for l in range (0, D):
    for c in range (0, D):
        if l==c:
            soma+=Matriz[l][c]

print (soma)
