# Só um valor ele automaticamente é parametro fim
# O contador sempre inicia a partir do 0, não do 1. Ou seja, 0 também conta como casa decimal.
for i in range(10): 
    print(i)

# Se tem dois valores, serão(parâmetro início, parâmetro fim)
for i in range(2, 10):
    print(i)

# Se tem três valores, eles serão (parâmetro início, parâmetro fim, controlador de passos)
for i in range(2, 10, 2):
    print(i)

# "for" percorre qualquer iterável. A variável de controle assume cada pedaço do texto.