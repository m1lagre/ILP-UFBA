inventario = []

while True:
    add = input()
    inventario.append(add)
    if 'fim' in inventario: break

livro = input()

if livro in inventario: print ('item encontrado')
else: print ('voce ainda nao descobriu este item') 