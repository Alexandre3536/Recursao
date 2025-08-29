import pygame
import sys
import time

# Inicialização do Pygame
pygame.init()

# Configurações da tela
LARGURA, ALTURA = 800, 600
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Torre de Hanói - Recursão Interativa")

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
AZUL = (50, 150, 255)
VERDE = (50, 255, 50)
VERMELHO = (255, 50, 50)
AMARELO = (255, 255, 0)

# Configurações das torres e discos
NUM_TORRES = 3
NUM_DISCOS = 4  # Ajuste de 3 a 6
LARGURA_DISCO = 20
ALTURA_DISCO = 20
ESPACO_TORRES = 150

# Posições das torres
TORRES_X = [200, 400, 600]
TORRES_Y = 500

# Inicializa torres
torres = [list(range(NUM_DISCOS, 0, -1)), [], []]

# Variáveis para arrastar discos
disco_selecionado = None
offset_x, offset_y = 0, 0

# Função para desenhar torres e discos
def desenhar_torres():
    TELA.fill(BRANCO)
    fonte = pygame.font.SysFont(None, 30)
    
    for i in range(NUM_TORRES):
        pygame.draw.rect(TELA, PRETO, (TORRES_X[i]-5, TORRES_Y-150, 10, 150))
        for j, disco in enumerate(torres[i]):
            larg = LARGURA_DISCO + disco*15
            x = TORRES_X[i] - larg//2
            y = TORRES_Y - ALTURA_DISCO*(j+1)
            pygame.draw.rect(TELA, AZUL if disco_selecionado != (i,j) else AMARELO, (x, y, larg, ALTURA_DISCO))
            texto = fonte.render(str(disco), True, BRANCO)
            TELA.blit(texto, (x + larg//2 - 7, y + 2))

    pygame.display.update()

# Função recursiva para solução automática
def hanoi(n, origem, destino, auxiliar):
    if n == 1:
        disco = torres[origem].pop()
        torres[destino].append(disco)
        desenhar_torres()
        pygame.time.delay(500)
    else:
        hanoi(n-1, origem, auxiliar, destino)
        hanoi(1, origem, destino, auxiliar)
        hanoi(n-1, auxiliar, destino, origem)

# Detecta torre mais próxima de x
def torre_mais_proxima(x):
    dist = [abs(x - tx) for tx in TORRES_X]
    return dist.index(min(dist))

# Loop principal
def main():
    global disco_selecionado, offset_x, offset_y
    clock = pygame.time.Clock()
    automatico = False

    while True:
        desenhar_torres()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Teclas
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    automatico = True

            # Mouse
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                for i in range(NUM_TORRES):
                    if torres[i]:
                        j = len(torres[i]) - 1
                        disco = torres[i][j]
                        larg = LARGURA_DISCO + disco*15
                        x = TORRES_X[i] - larg//2
                        y = TORRES_Y - ALTURA_DISCO*(j+1)
                        rect = pygame.Rect(x, y, larg, ALTURA_DISCO)
                        if rect.collidepoint(mx, my):
                            disco_selecionado = (i, j)
                            offset_x = mx - x
                            offset_y = my - y
                            break

            if event.type == pygame.MOUSEBUTTONUP and disco_selecionado:
                mx, my = event.pos
                torre_destino = torre_mais_proxima(mx)
                i, j = disco_selecionado
                disco = torres[i][j]

                # Regras: só mover disco do topo e não colocar maior sobre menor
                if j == len(torres[i])-1:
                    if not torres[torre_destino] or torres[torre_destino][-1] > disco:
                        torres[i].pop()
                        torres[torre_destino].append(disco)

                disco_selecionado = None

        # Movimento do disco sendo arrastado
        if disco_selecionado:
            mx, my = pygame.mouse.get_pos()
            i, j = disco_selecionado
            larg = LARGURA_DISCO + torres[i][j]*15
            y = my - offset_y
            x = mx - offset_x
            desenhar_torres()
            pygame.draw.rect(TELA, AMARELO, (x, y, larg, ALTURA_DISCO))
            pygame.display.update()

        # Solução automática
        if automatico:
            hanoi(NUM_DISCOS, 0, 2, 1)
            automatico = False

        clock.tick(60)

if __name__ == "__main__":
    main()
