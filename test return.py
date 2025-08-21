# Função para obter uma entrada válida dentro do intervalo de 0 a 100
def obter_numero_no_intervalo():
    while True:
        try:
            valor = int(input("Digite um número entre 0 e 100: "))
            if 0 <= valor <= 100:
                return valor  # Retorna o valor se estiver dentro do intervalo
            else:
                print("Por favor, digite um número entre 0 e 100.")
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")

# Chamada da função para obter a entrada limitada ao intervalo de 0 a 100
numero = obter_numero_no_intervalo()
print(f"Você digitou: {numero}")