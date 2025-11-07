# Lista de notas
notas = [8.5, 4.0, 10.0, 7.5, 6.0, 9.0]

# Variáveis auxiliares
soma = 0
contador_aprovadas = 0

# Loop para percorrer a lista
for nota in notas:
    soma += nota
    if nota >= 7.0:
        contador_aprovadas += 1

# Cálculo da média
media = soma / len(notas)

# Exibição dos resultados
print(f"Média das notas: {media:.2f}")
print(f"Quantidade de notas maiores ou iguais a 7.0: {contador_aprovadas}")