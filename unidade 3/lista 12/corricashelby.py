def encontrar():
    H = int(input())
    lista = list(map(int, input().split()))
    Target = int(input())
    for i in range (H):
        if lista[i] == Target: return print (i)


C = int(input())

for i in range (C):
    encontrar()
