A, B, C = map(int, input().split())

if A == B == C: print ('Empate')

elif A != B and A == C: print ('B')

elif B != C and A == B: print ('C')

elif A != B and B == C: print ('A')