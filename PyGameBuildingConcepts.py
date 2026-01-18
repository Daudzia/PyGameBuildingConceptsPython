import pygame
pygame.init()
screen = pygame.display.set_mode((700, 500))
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done  = True
    pygame.draw.rect(screen, (234, 180,255),(20,40,90,60))
    pygame.display.flip()