tab = []
Enemy = 0

for l in range (0, 8):
    linhas = list(map(int, input().split()))
    tab.append (linhas)

X, Y = map(int, input().split())

for l in range (0, 8):
    if tab[l][Y] == 2: Enemy += 1
    elif tab[l][Y] == 1 and not tab[X][Y]: break

for c in range (0, 8):
    if tab[X][c] == 2: Enemy += 1
    if tab[l][Y] == 1 and not tab[X][Y]: break

print (Enemy)


