soma = 0
numero = 0
for i in range(5):
    numero = int(input(f"Digite um número diferente de {numero}: "))

    soma = soma + numero

print(f"A soma dos números é: {soma}")