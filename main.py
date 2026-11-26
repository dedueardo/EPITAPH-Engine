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

# CAIXA DE DIALOGO

caixa = pygame.Surface((1200, 180), pygame.SRCALPHA)
caixa.fill((0, 0, 0, 180))

# ROTEIRIZAÇÃO

falas = [
    ("Negão do ZAP", "Matheus, cuidado! Vão gozar em você...", (255, 44, 44)),
    ("Matheus", "Bóooooooh", (120, 200, 255)),
    ("Negão do ZAP", "E será eu, quem irá no fim...", (255, 44, 44)),
    ("Matheus", "Ai patifou meo, para.", (120, 200, 255)),
]

# ESTADO

indice = 0 # numero da fala

rodando = True
while rodando: 
    # Entrada
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        avancar = False

        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            avancar = True
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
            avancar = True

        if avancar and indice < len(falas) - 1:
            indice = indice + 1

    # tela desenho
    nome_da_fala, texto_da_fala, cor_do_nome = falas[indice]
    nome = fonte.render(nome_da_fala, True, (cor_do_nome))
    texto = fonte.render(texto_da_fala, True, (255, 255, 255))

    tela.blit(fundo, (0, 0))
    tela.blit(caixa, (40, 500))
    tela.blit(nome, (60, 505))
    tela.blit(texto, (70, 580))
    pygame.display.flip()

    relogio.tick(60)

pygame.quit()