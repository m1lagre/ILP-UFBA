N, M = map(int, input().split())
lamina = []
virusl1 = True
virusl2 = True
virusc1 = True
virusc2 = True
aniquilado = 0, 0

for l in range (0, N):
        linha = list(map(int, input().split()))
        lamina.append(linha)

for l in range (0, N):
    if lamina[l][0] == 1 : virusl1 = False
    if lamina[l][M-1] == 1 : virusl2 = False



for c in range (0, M):
    if lamina[0][c] == 1 : virusc1 = False
    if lamina[N-1][c] == 1 : virusc2 = False


for l in range (0, N):
    for c in range (0, M):    
         if lamina[l][c] == 0 and virusl1 == False and virusc1 == False and virusl2 == False and virusc2 == False: aniquilado = l, c        


print (aniquilado[0], aniquilado[1])

