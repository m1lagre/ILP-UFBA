A, S = input().split()
A = int(A)

Z = '0'
B = ' '
E = 0
J = 0

if S == 'c':
    for i in range (1, (A+1)):
        J = (i*2-1)
        E = (A-i)
        print (f'{B*E} {Z*J}')
elif S == 'b' : 
    for i in range (A, 0, -1):
        J = (i*2-1) 
        E = (A-i) 
        print (f'{B*E} {Z*J}')
    

