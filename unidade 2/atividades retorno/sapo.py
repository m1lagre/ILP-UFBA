S, N = map(int, input().split())
pedras = [0] * N
saltos = []

for n in range (S):
    add = int(input())
    saltos.append(add)

for n in (saltos):
    for i in range (0, N, n):
        pedras[i] = 1

print (*pedras)

