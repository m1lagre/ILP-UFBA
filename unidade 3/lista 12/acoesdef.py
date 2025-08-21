def somar(x, y):
    Total = 0
    Total += (lValor[x] * y)
    return Total

def busca_binaria(lNome, Nome):
    inicio = 0
    fim = len(lNome) - 1
    
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lNome[meio] == Nome:
            return meio
        elif lNome[meio] < Nome:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1  

CustoTot = 0
N = int(input())

lNome = []
lValor = []

for i in range(N):
    Nome, Valor = input().split()
    lNome.append(Nome)
    lValor.append(int(Valor))

Compras = int(input())
for i in range(Compras):
    Nome, Valor = input().split()
    Valor = int(Valor)

    index = busca_binaria(lNome, Nome)

    if index != -1:
        CustoTot += somar(index, Valor)

print (CustoTot)