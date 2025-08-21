#n, k= map(int, input().split())

#i, j= 1, 1

#while j <= k:
   # print (i, j)
    #j= j + 1

#while i <= n:
   # print (i, j)
   #i= i + 1

n, k= map(int, input().split())

i = 1
j = 1

for j in range (1, k+1):
    print (f"{i} {j}")

for j in range (1, k+1):
    print (f"{n} {j}")    
    