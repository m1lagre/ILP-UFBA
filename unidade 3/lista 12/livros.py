def achar_consoantes (livro):
    count = 0
    consoantes = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
    lista_consoantes = [letra for letra in consoantes]
    consoantes_livro = [letra for letra in livro]
    for i in range (len(consoantes_livro)):
       if consoantes_livro[i] in lista_consoantes: count += 1
       
    if count > T: return print("0")
    else: return print ("1")

N, T = map(int, input().split())

for i in range (N):
    livro = input()
    achar_consoantes(livro)

