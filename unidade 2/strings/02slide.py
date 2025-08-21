DOC = input("Por favor, insira CNPJ ou CPF:\n")
CPF = False
CNPJ = False

if DOC.count('/') == 1:
    while CNPJ == False:
        if DOC.count (".") == 2 and DOC.count ('-') == 1: CNPJ = True
        else: DOC = input("Por favor, insira o CNPJ no formato correto")
elif DOC.count (".") == 2 and DOC.count ('-') == 1: CPF = True
else: print ('Por favor, insira o CPF no formato correto') ; 
while CPF == True:
    if DOC.count (".") == 2 and DOC.count ('-') == 1: CPF = False ; print ("Bem vindo seu coco")
    else: DOC = input("Por favor, insira o CNPJ no formato correto")


