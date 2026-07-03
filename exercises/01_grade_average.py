#Peça ao usuário para digitar três notas (podem ser números com casas decimais).
#Calcule a média aritmética das três notas.
#Exiba uma mensagem dizendo se o aluno foi aprovado (média maior ou igual a 6) ou reprovado (média menor que 6).

numero_notas = int(input("Insira o numero de notas a serem calculadas: "))

notas = []

for i in range(1, numero_notas + 1):
    nota = float(input(f"Insira a nota {i}: "))
    notas.append(nota)

media = sum(notas) / len(notas)

if media >= 6:
    print(f'Aluno passou com média {media}')
else:
    print(f'Aluno reprovado com média {media}')
