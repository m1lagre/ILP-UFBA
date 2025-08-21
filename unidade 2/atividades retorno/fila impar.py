N = int(input())
Senhas = []

for i in range (0, N):
    add = int(input())
    Senhas.append(add)

Senhas = sorted(Senhas)

for i in Senhas:
    if i % 2 != 0: print (i)

for i in Senhas:
    if i % 2 == 0: print (i)

