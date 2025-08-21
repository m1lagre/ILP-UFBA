from bisect import bisect_right

def consultar(city, i):
    Inundadas = 0
    for linha in city:
        Inundadas += bisect_right(linha, i)
    print(Inundadas)

city = []
N, M = map(int, input().split())
for i in range(N):
    addcity = list(map(int, input().split()))
    addcity.sort()
    city.append(addcity)

Q = int(input())
H = list(map(int, input().split()))

for i in range(Q):
    consultar(city, H[i])