E, N, D, F = map(int, input().split())

E = E-(N*15)


if E > 0: K = 1
   
else: K = 0 



E = K*E+(D*10) 
E = K*E-(F*15)   


if E > 0: print ("Conseguiu chegar na ilha")
else: print ("Nao conseguiu chegar na ilha")
