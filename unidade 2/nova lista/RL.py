N = int(input())
X = list(map(int, input().split()))
HPmax = int(input())
HP = HPmax
Die = False

for i in X:
        if i == 0:
            HP += 0
        if i == 1:
            HP = HPmax
        if i > 1:
            HP -= i
        if HP <= 0:
            break

if HP > 0:
    print ('Yes, you can')
else: print ('You Died')


