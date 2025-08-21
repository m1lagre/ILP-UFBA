BDay = input("Data de nascimento:\n")
Correct = False
while BDay.count("/") != 2:
    BDay = input("insira a data no padrão xx/xx/xxxx\n")

while Correct == False:
    BDay = BDay.split("/")
    if len(BDay[0]) == 2 and len(BDay[1]) == 2 and len(BDay[2]) == 4: Correct = True
    else: BDay = input("insira a data no padrão xx/xx/xxxx\n")