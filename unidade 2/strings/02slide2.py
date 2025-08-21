DOC = input("Por favor, insira CNPJ ou CPF:\n")
CPF = False
CNPJ = False

if DOC.count('/'):
    Type = "CNPJ"
    DOC = DOC.replace("/"," ") ; DOC = DOC.replace(".","") ; DOC = DOC.replace("-","")
else: Type = "CPF" ; DOC = DOC.replace(".","") ; DOC = DOC.replace("-","")

print (DOC)
print (Type)