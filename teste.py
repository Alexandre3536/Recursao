import pygame
import time

# Cores em RGB
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)
AZUL = (0, 0, 255)
VERDE = (0, 255, 0)

# Dimensões da tela e dos blocos
TAMANHO_BLOCO = 40
TELA_LARGURA = 7 * TAMANHO_BLOCO
TELA_ALTURA = 7 * TAMANHO_BLOCO

# O mapa do labirinto
# 0: Caminho livre
# 1: Parede
# 2: Caminho percorrido
# 3: Saída
mapa_labirinto = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 0, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 3],
    [1, 1, 1, 1, 1, 1, 1]
]

pygame.init()
tela = pygame.display.set_mode((TELA_LARGURA, TELA_ALTURA))
pygame.display.set_caption("Labirinto com Recursão")

# --- Funções de Desenho ---
def desenhar_labirinto():
    for linha in range(len(mapa_labirinto)):
        for coluna in range(len(mapa_labirinto[0])):
            cor = BRANCO
            if mapa_labirinto[linha][coluna] == 1:
                cor = PRETO  # Parede
            elif mapa_labirinto[linha][coluna] == 2:
                cor = AZUL   # Caminho percorrido
            elif mapa_labirinto[linha][coluna] == 3:
                cor = VERMELHO # Saída
            
            # Desenha o quadrado na tela
            pygame.draw.rect(tela, cor, [coluna * TAMANHO_BLOCO, linha * TAMANHO_BLOCO, TAMANHO_BLOCO, TAMANHO_BLOCO], 0)

            # Desenha a borda para separar os blocos
            pygame.draw.rect(tela, PRETO, [coluna * TAMANHO_BLOCO, linha * TAMANHO_BLOCO, TAMANHO_BLOCO, TAMANHO_BLOCO], 1)

# --- A Função Recursiva (a formiga exploradora) ---
def a_formiga_explora(mapa, linha, coluna):
    # Condições de parada (casos base)
    if not (0 <= linha < len(mapa) and 0 <= coluna < len(mapa[0])):
        return False
    if mapa[linha][coluna] == 1:
        return False
    if mapa[linha][coluna] == 2:
        return False
    if mapa[linha][coluna] == 3:
        print("Saída encontrada!")
        return True
        
    # Deixa a migalha (marca o caminho)
    mapa[linha][coluna] = 2
    
    # Atualiza a tela para mostrar o movimento
    desenhar_labirinto()
    pygame.display.flip()
    time.sleep(0.1) # Pausa para a animação

    # Tenta ir em todas as direções
    if a_formiga_explora(mapa, linha - 1, coluna):
        return True
    if a_formiga_explora(mapa, linha + 1, coluna):
        return True
    if a_formiga_explora(mapa, linha, coluna - 1):
        return True
    if a_formiga_explora(mapa, linha, coluna + 1):
        return True
        
    # Se chegou em um beco sem saída, "apaga" a migalha
    mapa[linha][coluna] = 0
    
    # Atualiza a tela novamente para mostrar o retorno
    desenhar_labirinto()
    pygame.display.flip()
    time.sleep(0.1) # Pausa para a animação
    
    return False

# --- Loop principal do jogo ---
executando = True
while executando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

    # Inicia a busca pela saída
    if not a_formiga_explora(mapa_labirinto, 1, 1):
        print("Não foi possível encontrar a saída.")
    
    # Desenha o labirinto final na tela
    desenhar_labirinto()
    pygame.display.flip()
    
    # O loop termina após a busca
    executando = False 

pygame.quit()
