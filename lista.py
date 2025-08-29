def tamanho_lista(lista):
    if not lista:  # Caso base
        return 0
    return 1 + tamanho_lista(lista[1:])  # Caso recursivo

lista = [3, 5, 7]
print(tamanho_lista(lista))  # Saída: 3
