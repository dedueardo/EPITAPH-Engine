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

CARACTERES_POR_SEGUNDO = 40 # velocidade da fala
VELOCIDADE_PAUSA_FINAL = 6 # dps de .!?
VELOCIDADE_PAUSA_VIRGULA = 12 # dps de , 

indice = 0 # numero da fala
caracteres_visiveis = 0.0 # letras

ultima_chave = None # essa é para o cache, a última coisa que desenhou
nome = None
texto = None

rodando = True
while rodando: 
    dt = relogio.tick(60) / 1000 # segundos desde o ultimo frame

    nome_da_fala, texto_da_fala, cor_do_nome = falas[indice]

    # entrada
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        avancar = False

        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            avancar = True
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
            avancar = True

        if avancar:
            if caracteres_visiveis < len(texto_da_fala):
                # texto ainda não terminou mostra tudo de uma vez
                caracteres_visiveis = len(texto_da_fala)
            elif indice < len(falas) - 1:
                # vai para proxima fala 
                indice = indice + 1
                caracteres_visiveis = 0.0
                nome_da_fala, texto_da_fala, cor_do_nome = falas[indice]

    # atualizacao

    if caracteres_visiveis < len(texto_da_fala):
        velocidade_atual = CARACTERES_POR_SEGUNDO

        quantidade_atual = int(caracteres_visiveis)
        if quantidade_atual > 0:
            ultima_letra = texto_da_fala[quantidade_atual - 1]
            if ultima_letra in ".!?":
                velocidade_atual = VELOCIDADE_PAUSA_FINAL
            elif ultima_letra == ",":
                velocidade_atual = VELOCIDADE_PAUSA_VIRGULA
                
        caracteres_visiveis = caracteres_visiveis + velocidade_atual * dt

    # tela desenho
    quantidade = int(caracteres_visiveis) # só letras inteiras
    chave_atual = (indice, quantidade)
    if chave_atual != ultima_chave: # algo mudou? redesenha
        nome = fonte.render(nome_da_fala, True, cor_do_nome)
        texto = fonte.render(texto_da_fala[:quantidade], True, (255, 255, 255))
        ultima_chave = chave_atual
    

    tela.blit(fundo, (0, 0))
    tela.blit(caixa, (40, 500))
    tela.blit(nome, (60, 505))
    tela.blit(texto, (70, 580))
    pygame.display.flip()

pygame.quit()