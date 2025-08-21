from math import fabs

def criptografar(chave, N, planets):
    chave = list(chave)
    tamanho = len(chave)
    count = tamanho - (N*len(planets))
    count = int(fabs(count))
    return (count)

planets = []
chave = input().strip()
N = int(input())

for n in range (N):
    planetsadd = input()
    planets.append(planetsadd)

print (planets[criptografar(chave, N, planets)])    