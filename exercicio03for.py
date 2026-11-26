# Pegar o exercício de classificação de notas e fazer o programa pedir a nota de 10 alunos.
# Quando é necessário uma variável de soma ou algo do tipo fora do for.
""" aluno = 0
nota = 0 """

for aluno in range(10):
    nome = input(f"Digite o nome do {aluno + 1}° aluno: ")
    nota = float(input(f"Digite a nota do {aluno + 1}° aluno: "))

    match nota:
        case n if n >= 9 and n <= 10:
            print(f"Nome: {nome}\nNota: {nota}\nConceito A - Excelente!")

        case n if n >= 7 and n < 9:
            print(f"Nome: {nome}\nNota: {nota}\nConceito B - Bom.")

        case n if n >= 5 and n < 7:
            print(f"Nome: {nome}\nNota: {nota}\nConceito C - Regular...")

        case n if n <= 5 and n >= 0:
            print(f"Nome: {nome}\nNota: {nota}\nConceito D - Reprovado ;(")

        case _:
            print(f"Nota inválida. Favor refazer os cálculos")