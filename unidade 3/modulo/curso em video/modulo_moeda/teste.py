from moeda import *

num = int(input("A moeda custa:\n"))
print (f"o preço da moeda dobrou agora custa {moeda(dobrar(num))}")
print (f"o preço da moeda caiu 20% agora custa {moeda(diminuir(num, 20))}")
print (f"o preço da moeda 20% agora custa {moeda(aumentar(num, 20))}")
print (f"o preço da moeda caiu pela metade agora custa {(metade(num, True))}")
