import pygame

pygame.init()
tela = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("EPITAPH Engine")
relogio = pygame.time.Clock()

rodando = True
while rodando: 
    # Entrada
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    
    # tela desenho

    tela.fill((30, 30, 46))
    pygame.display.flip()

    relogio.tick(60)

pygame.quit()