import bisect

def search():
    for r in R:
        idx = bisect.bisect_left(I, r)
        if idx < X and I[idx] == r:
            return True
    return False

X = int(input())
I = list(map(int, input().split()))
N = int(input())
R = list(map(int, input().split()))

if search():
    print('Preparem o vidro de dragao!!!')
else:
    print('E assim termina nossa vigilia')