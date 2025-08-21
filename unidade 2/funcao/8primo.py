def Prime(x):
    global itsprime
    if x <= 1:itsprime = False
    elif x%2 != 0 and x%3 != 0 and x%5 != 0 and x%7 != 0 and x%9 != 0 or x == 2 or x == 3 or x == 5 or x == 7: itsprime = True
    else: itsprime = False
    return None

x = int(input())
Prime(x)

if itsprime == True: print ("Yes, it is")
else: print ("No, it's not")