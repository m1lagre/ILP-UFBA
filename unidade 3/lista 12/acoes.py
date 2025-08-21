def tempotot(tempo):
    seg = 0
    min = 0
    hora = 0
    hora = (tempo//3600)
    min= ((tempo%3600)/60) 
    min = int(min)
    seg =(((tempo%3600)/60)-min)*60
    seg = int(seg)

    return (f'{hora}h {min}m {seg}s')

tempo = int(input())

print (tempotot(tempo))