A = int(input())
B = int(input())
P = 0
for i in range(A,B+1):
    if i%2==0:
        P += 1
        print(i, end=' ')
print (f'\n{P}')