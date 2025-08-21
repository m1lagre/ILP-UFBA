def search ():
    i = 0
    W = False
    while  W == False:
        if i >= X : break
        if I[i] in R:  W = True ; break
        i += 1
    return W

X = int(input())
I = list(map(int, input().split()))
N = int(input())
R = list(map(int, input().split()))


   
if search() == True : print ('Preparem o vidro de dragao!!!')
else: print ('E assim termina nossa vigilia')
 