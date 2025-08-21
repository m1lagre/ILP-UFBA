A, T = map(int, input().split())


participantes = []
for i in range(A):
    add = input()
    participantes.append(add)


turnos = []
for i in range(T):
    add2 = list(map(int, input().split()))
    turnos.append(add2)


for l in range(T):
    R = turnos[l][0]
    indices_para_remover = turnos[l][1:R + 1]
    for indice in indices_para_remover:
        participantes.pop(indice)   


print(f'{participantes[0]} venceu!')
