import numpy as np

n = int(input())

def somex():
    print('digite as coordenadas de x')
    x = []
    totx= 0
    for i in range(n):
        add = float(input())
        x.append(add)
        totx += x[i]
    return x, totx

def somey():
    print('digite as coordenadas de y')
    y = []
    toty= 0
    for i in range(n):
        add = float(input())
        y.append(add)
        toty += y[i]
    return y, toty

def prodxy (x, y):
    totprod = 0
    for i in range (n):
        add = (x[i]*y[i])
        totprod += add
    return totprod

def xexp (x):
    totxexp = 0
    for i in range (n):
        add = x[i]*x[i]
        totxexp += add
    return totxexp

x, totx = somex()
y, toty = somey()
totprod = prodxy(x, y)
totxexp = xexp (x)


a = ((totx*toty)-(n*totprod))/((totx*totx)-(n*totxexp))
b = ((totprod*totx)-(totxexp*toty))/((totx*totx)-(n*totxexp))

print (f'esse é o a= {a} esse é o seu b= {b}')






