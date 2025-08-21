ilhas = []

for i in range (0, 10):
    add = list((input().split()))
    ilhas.append(add)

for l in range (0,10):
    for c in range (0,10):
        if ilhas[l][c] == "t" and ilhas[l-1][c] == "*" and ilhas[l+1][c] == "*" and ilhas[l][c-1] == "*" and ilhas[l][c+1] == "*": ilhas[l-1][c] = "p" ; ilhas[l+1][c] = "p" ; ilhas[l][c-1] = "p" ; ilhas[l][c+1] = "p"


print (ilhas)