def somar_recursivo(lista):
    # Caso Base: Se a lista estiver vazia, a soma é 0.
    if not lista:
        return 0
    # Caso Recursivo: Soma o primeiro elemento com o resultado da chamada da função para o restante da lista.
    else:
        return lista[0] + somar_recursivo(lista[1:])

numeros = [1, 2, 3, 4]
print(f"Soma (recursão): {somar_recursivo(numeros)}") # Saída: 10