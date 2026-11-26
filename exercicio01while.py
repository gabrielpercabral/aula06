contador = 0
elegivel = 0
while contador < 10:
    nome = input("Digite o seu nome: ")
    idade = int(input("Digite a sua idade: "))

    if idade >= 18:
        print("Candidato Elegível!")
        elegivel += 1

    else:
        print("Candidato Inelegível.")
    contador += 1

print(f"Candidato elegíveis: {elegivel}")