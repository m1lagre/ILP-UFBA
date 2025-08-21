X1, Y1, X2, Y2 = map(int, input().split())

Pedestre = (((X1**2)+(Y1**2))**0.5)
Buraco = ((((X2-X1)**2)+((Y2-Y1)**2))**0.5)

if Pedestre <= 7 and Buraco <= 5 : print ("Aprovado no teste")

elif Pedestre > 7 and Buraco > 5 :
    print ('Nao passou no teste')

elif Pedestre > 7 :
    print ("Pedestre nao identificado")

elif Buraco > 5 :
    print ("Buraco nao identificado")

