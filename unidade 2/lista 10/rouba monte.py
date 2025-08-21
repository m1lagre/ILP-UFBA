J, P = map(int, input().split())
C = []

for i in range (J):
    add = list(map(int, input().split()))
    C.append(add)

for c in range (0, P):
    Winner = 0
    Compare = -1
    for l in range (0, J): 
        if C[l][c] > Compare: Winner = l ; Compare = C[l][c]
    print (Winner)