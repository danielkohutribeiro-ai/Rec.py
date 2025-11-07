# Listas dadas
lista_A = [1, 2, 3, 4, 5]
lista_B = [4, 5, 6, 7, 8]

# Lista para armazenar os elementos comuns
comuns = []

# Percorre cada elemento da lista_A
for elemento in lista_A:
    if elemento in lista_B:
        comuns.append(elemento)

# Exibe o resultado
print("Elementos comuns:", comuns)