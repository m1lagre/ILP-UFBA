N = int(input())
F = list(map(int, input().split()))

for n in range ((N-1), -1, -1):
    print (f'{n+1}: {F[n]}')