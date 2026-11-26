# Criar um while que irá fazer a soma dos valores digitados pelo usuário
# Se o usuário digitar 0, finaliza a soma.

soma = 0

while True:
    valor = float(input("Digite um valor (Digite 0 para finalizar a soma): "))
    if valor == 0:
        print("Saindo do programa...")
    soma += valor
    break
    
print(f"A soma dos valores é: {soma}")