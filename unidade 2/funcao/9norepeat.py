def Unic(list):
    global repnumbers
    unic = []
    repnumbers = []
    for i in list:
        if i not in unic:
            unic.append (i)
        elif i not in repnumbers: repnumbers.append (i)

    return unic

list = list(map(int, input().split()))

print (Unic(list))
print (repnumbers)