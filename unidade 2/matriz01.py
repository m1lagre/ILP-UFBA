matriz = []
linha, coluna = map(int, input().split())

for l in range (linha):
    add = list((map(int, input().split())))
    matriz.append (add)

print (f"{matriz} end=" "")