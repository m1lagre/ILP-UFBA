n=int(input())
matriz=[]
linha=[]
coluna=[]
verdade1=verdade2=verdade3=verdade4=True
for i in range(0,n):
    lista=list(input().split())
    if 'S' in lista:
        linha=lista[:]
    matriz.append(lista)
for l in range(0,n):
    for c in range(0,n):
        if matriz[l][c]=='S':
            y=c
for l in range(0,n):
    coluna.append(matriz[l][y])

for i in range(0,n):
    if linha[i]=='C':
        verdade1=False
    if linha[i]=='O':
        verdade1=True
    if linha[i]=='S':
        break

for i in range(n-1,-1,-1):
    if linha[i]=='C':
        verdade2=False
    elif linha[i]=='O':
        verdade2=True
    elif linha[i]=='S':
        break

for i in range(0,n):
    if coluna[i]=='C':
        verdade3=False
    elif coluna[i]=='O':
        verdade3=True
    elif coluna[i]=='S':
        break

for i in range(n-1,-1,-1):
    if coluna[i]=='C':
        verdade4=False
    elif coluna[i]=='O':
        verdade4=True
    elif coluna[i]=='S':
        break

if verdade1==verdade2==verdade3==verdade4==True:
    print('Barra Limpa')
else:
    print('Estou sendo visto!')