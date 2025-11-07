# Inicializa o contador
num = 101

# Loop infinito
while True:
    # Verifica se o número é divisível por 7 e por 3
    if num % 7 == 0 and num % 3 == 0:
        print("O primeiro número inteiro acima de 100 divisível por 7 e 3 é:", num)
        break  # Encerra o loop
    # Incrementa o contador
    num += 1