from bisect import bisect_left

def procurar(N, cartas):
    cartas_set = set(cartas) 
    possui = []
    M = int(input().strip())
    
    for i in range(M):
        possuiadd = input().strip()
        possui.append(possuiadd)
    
    possui.sort()
    
    contagem = 0
    for carta in possui:
        if bisect_left(cartas, carta) < len(cartas) and cartas[bisect_left(cartas, carta)] == carta:
            contagem += 1
    
    if contagem >= M: 
        print("Jaden pode se tornar o Rei dos Jogos")
    else:
        print("Jaden nao pode se tornar o Rei dos Jogos")


cartas = []
N = int(input().strip())
for i in range(N):
    cartasadd = input().strip()
    cartas.append(cartasadd)


procurar(N, cartas)