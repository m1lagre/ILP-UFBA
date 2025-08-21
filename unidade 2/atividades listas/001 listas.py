N = int(input())

v1 = list(map(int, input().split()))
v2 = list(map(int, input().split()))
produto = 0

for i in range (N):
    produto += (v1[i]*v2[i])

print (produto)