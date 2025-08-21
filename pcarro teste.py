N, Y = map(float, input().split())
N = int(N)
meses = 0
caixinha = 0

for i in range (N):
    acresc = float(input())
    caixinha += acresc
    if caixinha < Y:
        meses += 1



if caixinha >= Y: caixinha = (caixinha - Y) ; meses = (meses+1)
else: meses = 0

print (f'{meses} {caixinha:.{2}f}') 
