import pygame

pygame.init()
tela = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("EPITAPH Engine")
relogio = pygame.time.Clock()

# ESTADO (APRENDIZADO)

x = 0  # posicao horizontal
velocidade = 5   # pixels movimentados

rodando = True
while rodando: 
    # Entrada
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    x = x + velocidade # ATUALIZA O ESTADO (APRENDIZADO)
    
    if x > 1200:
        velocidade = -5
    
    if x < 0: # bateu na esquerda ele volta
        velocidade = 5
    
    # tela desenho

    tela.fill((30, 30, 46))
    pygame.draw.rect(tela, (255, 100, 100), (x, 300, 80, 80))
    pygame.display.flip()

    relogio.tick(60)

pygame.quit()