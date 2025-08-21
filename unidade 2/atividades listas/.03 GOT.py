N, M = map(int, input().split())
V = list(map(int, input().split()))
P = list(map(int, input().split()))
F = 0


for i in range (0, M):
    if V[P[i]] == 1 and V[P[i]+1] == 1 and V[P[i]+2] != 1: F += 1


print (F)

