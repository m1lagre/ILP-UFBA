N, Y = map(float, input().split())
N = int(N)
meses = 0
meses = int(meses)
caixinha = 0
F = True 

for i in range (N):
    acresc = float(input())
    caixinha += acresc
    while caixinha < Y:
        meses += 1
        break


if caixinha >= Y: caixinha -= - Y ; meses += 1
else: F = False



print (f'{meses*int(F)} {caixinha:.{2}f}')