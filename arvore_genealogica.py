class Pessoa:
    def __init__(self, nome, olhos_azuis, pai=None, mae=None):
        self.nome = nome
        self.olhos_azuis = olhos_azuis
        self.pai = pai
        self.mae = mae

def contar_ascendentes_olhos_azuis(pessoa):
    if pessoa is None:  # Caso base
        return 0
    
    count = 1 if pessoa.olhos_azuis else 0
    
    return count + contar_ascendentes_olhos_azuis(pessoa.pai) + contar_ascendentes_olhos_azuis(pessoa.mae)

# Criação da Árvore Genealógica
avo_paterno = Pessoa("Avô Paterno", True)
pai = Pessoa("Pai", False, avo_paterno, None)
mae = Pessoa("Mãe", True, None, None)
eu = Pessoa("Eu", False, pai, mae)

print(contar_ascendentes_olhos_azuis(eu))  # Saída: 2
