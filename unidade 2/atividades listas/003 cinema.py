N = int(input())
P = int(input())
Assentos = list(range(1, (N+1)))

if P != 0:
    Pagos = list(map(int, input().split()))
    for n in Pagos:
        if n in Pagos and n in Assentos: 
            Assentos.remove(n)

for n in Assentos:
    print (f'{n}', end=' ')
