N, M =  map(int, (input().split()))
pop = (N-M)
placas = list(map(int, input().split()))
placasOK = []
placas.reverse()
add = 0

for n in range (N):
    if placas[n] > 0: placasOK.append(placas[n])
 
while len(placasOK) != M:
    placasOK.pop()

placasOK.reverse()

print (*placasOK)