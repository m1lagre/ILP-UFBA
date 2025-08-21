N = int(input())
B = ' '


for i in range (1, (N+1)):
    L = (N-i)
    J = (i*2-1)
    print (f'{L*B}{str(i)*J}')