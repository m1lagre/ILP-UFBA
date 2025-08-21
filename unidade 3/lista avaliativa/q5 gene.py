def sequencia(DNA):
    n = len(DNA)
    meio = n // 2

    if DNA[0] == 'c' and DNA[meio] == 'a' and DNA[-1] == 't':
        return True
    else:
        return False

DNA = input()

sequencial = sequencia(DNA)
if sequencial:
    print("Possui sequencia")
else:
    print("Nao possui sequencia")