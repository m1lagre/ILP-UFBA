box = int(input())
emerald = list(map(int, input().split()))
num_emerald = int(input())
exist = False

for i in range (0, box):
    if emerald[i] == num_emerald: exist = True

if exist == True: print (num_emerald)
else: print ("-1")