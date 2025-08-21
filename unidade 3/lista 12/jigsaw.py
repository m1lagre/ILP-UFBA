strings = input()
Q, P = input().split()
Q = int(Q)

def verificar_ocorrencias(strings, P):
    strings = strings.replace(" ", "")
    contagem = strings.count(P)
    return contagem

contagemfinal = verificar_ocorrencias(strings, P)

verificar_ocorrencias(strings, P)

if contagemfinal == Q:
    print (f"{contagemfinal}\nSIM!")
else: print (f"{contagemfinal}\nNAO!")