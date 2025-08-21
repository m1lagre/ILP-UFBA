N, M = map(int, input().split())
lamina = []
virus = True
aniquilado = 0, 0

for l in range (0, N):
    linha = list(map(int, input().split()))
    lamina.append(linha)


for l in range (0, N):
    for c in range (0, M): 
        if lamina[0][c] == 1 and lamina[N-1][c] : virus = False
        
for c in range (0, M):
    if lamina[0][c] == 1 and lamina[N-1][c] : virus = False
    else: virus = True

print(virus)

for l in range (0, N):
    if lamina[l][0] == 1 and lamina[l][M-1] : virus = False
    else: virus = True    

print(virus)

for l in range (0, N):
    for c in range (0, M):    
         if lamina[l][c] == 0 and virus == False: aniquilado = l, c        


print (aniquilado)
