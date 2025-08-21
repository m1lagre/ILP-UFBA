N = int(input())
U = list(map(int, input().split()))
V = list(map(int, input().split()))
D = list(map(int, input().split()))

iD = [x + y for x, y in zip(U, V)]


if D == iD: print ('OK')
else: print ('NOPE :(')
