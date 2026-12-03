
aprovados = 0
nota = float(input("Digite a nota do aluno (negativa para encerrar): "))
while nota >= 0:
    if nota >= 7:
        aprovados = aprovados + 1
        nota = float(input("Digite a nota do próximo aluno (negativa para encerrar): "))
print("Quantidade de alunos aprovados:", aprovados)
