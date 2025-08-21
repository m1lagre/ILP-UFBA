def aumentar(num, x):
    porcentagem = (x/100)
    aumento = num*porcentagem
    return (num+aumento)

def diminuir(num, x):
    porcentagem = (x/100)
    aumento = num*porcentagem
    return (num-aumento)

def dobrar(num):
    return (num*2)


def metade(num, y):
    if y == True: return moeda((num/2))
    else:
        return (num/2)
    

def moeda(x):
    return (f'R${x:.2f}')
    