N, M = map(int, input().split())
L = list(map(int, input().split()))

placas = [n for n in L if 120 >= n >= 20]
for n in placas:
    print (f'{n}', end =' ')
