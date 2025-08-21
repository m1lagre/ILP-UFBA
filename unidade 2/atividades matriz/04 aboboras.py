N = int(input())
matriz = []
Htot = 0
Rtot = 0

for l in range (0, N):
    linhas = list(map(int, input().split()))
    matriz.append (linhas)

H, R = map(int, input().split())

for c in range(0, N):
    Htot += matriz[H][c]

for l in range(0, N):
    Rtot += matriz[l][R]

if R>=H:
    Htot -= matriz[H][R]
else: Rtot -= matriz[H][R]


print (f'Harry {Htot}\nRon {Rtot}')

