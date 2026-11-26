import pygame
from pathlib import Path 

# CAMINHOS

PASTA_BASE = Path(__file__).parent
PASTA_ASSETS = PASTA_BASE / "jogos" / "exemplo" / "assets"

# INICIALIZAÇÃO

pygame.init()
tela = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("EPITAPH Engine")
relogio = pygame.time.Clock()

# CARREGA RECURSOS

fundo = pygame.image.load(PASTA_ASSETS / "fundo.png").convert()
fundo = pygame.transform.smoothscale(fundo, tela.get_size())

fonte = pygame.font.Font(None, 40)
texto = fonte.render ("Matheus, cuidado! Vão gozar em você...", True, (255, 255, 255))

# CAIXA DE DIALOGO

caixa = pygame.Surface((1200, 180), pygame.SRCALPHA)
caixa.fill((0, 0, 0, 180))

rodando = True
while rodando: 
    # Entrada
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    
    # tela desenho

    tela.blit(fundo, (0, 0))
    tela.blit(caixa, (40, 500))
    tela.blit(texto, (70, 530))
    pygame.display.flip()

    relogio.tick(60)

pygame.quit()