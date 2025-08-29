def fatorial(n):
    """
    Calcula o fatorial de um número usando recursão.
    """
    # Caso Base: O fatorial de 0 ou 1 é 1
    if n <= 1:
        return 1
    # Caso Recursivo: Chama a si mesma com um número menor
    else:
        return n * fatorial(n - 1)

# Pede ao usuário para digitar um número
try:
    numero_digitado = int(input("Digite um número para calcular o fatorial: "))
    
    # Verifica se o número é negativo e lida com o erro
    if numero_digitado < 0:
        print("Fatorial não existe para números negativos.")
    else:
        resultado = fatorial(numero_digitado)
        print(f"O fatorial de {numero_digitado} é {resultado}.")

except ValueError:
    print("Entrada inválida. Por favor, digite um número inteiro.")