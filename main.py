import pygame

pygame.init()

pantalla = pygame.display.set_mode((400, 300))

ejecutando = True

while ejecutando:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            ejecutando = False

    pygame.display.update()

pygame.quit()