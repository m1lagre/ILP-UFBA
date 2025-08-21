def soma_fibonacci(k, j):
    a, b = 0, 1
    soma = 0
    
    while b <= j:
        if a >= k:
            soma += a
        a, b = b, a + b
        
    return soma

# Entrada de dados
k, j = map(int, input().split())

# Chamada da função e impressão do resultado
print(soma_fibonacci(k, j))