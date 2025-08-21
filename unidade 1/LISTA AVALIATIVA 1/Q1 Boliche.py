A, B, C = map(int, input().split())
X = (A*B)

if A and B and C <= 100 and C < X : print ("S")
elif  A and B and C <= 100 and C >= X : print("N")
else: print ("Por favor, digite apenas números de 0 a 100!")