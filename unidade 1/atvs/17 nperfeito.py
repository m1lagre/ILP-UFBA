X= int(input())
s= 0
for i in range(1,X):
    if X%i==0:
        s+=i
if X==s:
    print (f'{X} eh perfeito')
else: print (f'{X} nao eh perfeito')