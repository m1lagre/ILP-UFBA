x, y = map(int, input().split())

if x == 0: print ("branca")
elif x >= 1 and y <= 71: print ("amarela")  
elif x >= 1 and 71 < y <= 89: print ("roxa")    
elif x >= 1 and 89 < y <= 109: print ("verde")                                                 
elif x >= 1 and 109 < y <= 119: print ("azul")
else: print ("marrom")   
