def contar(papel):
    letras = [letras for letras in papel]
    npassword = len(letras)
    npassword = str(npassword) 
    return npassword

senha = ''

for i in range (6):
    papel = input()
    senha = (senha+(contar(papel)))

print (senha)
    