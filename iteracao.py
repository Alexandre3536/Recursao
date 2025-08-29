def somar_iterativo(lista):
    total = 0
    # Loop: Percorre cada número na lista, somando-o ao total.
    for numero in lista:
        total += numero
    return total

numeros = [1, 2, 3, 4]
print(f"Soma (iteração): {somar_iterativo(numeros)}") # Saída: 10