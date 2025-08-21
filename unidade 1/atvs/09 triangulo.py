a = int(input())
b = int(input())
c = int(input())

if abs(b-c)<a<(b+c) or abs(a-c)<b<(a+c) or abs(a-b)<c<(a+b): 
    print ("Forma triangulo")
else: print("Nao forma triangulo")


