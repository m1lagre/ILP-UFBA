N = int(input())

alunos = {}
for i in range(N):
    dados = input().split()
    matricula = dados[0]
    sobrenome = dados[1]
    nome = dados[2]
    alunos[matricula] = f'{nome}: {sobrenome}'

M = int(input())

for i in range(M):
    matricula = input()
    if matricula in alunos:
        print(alunos[matricula])
    else:
        print("Aluno nao encontrado")
