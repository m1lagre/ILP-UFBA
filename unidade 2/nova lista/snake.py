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


print (linha)