N = int(input())
P = list(map(int, input().split()))
Duplice = False
fim = -1


for n in range (N):
    for num in range (0, n, 1):
        if P[n] == P[num] and Duplice == False: fim = P[n] ; Duplice = True

print (fim)