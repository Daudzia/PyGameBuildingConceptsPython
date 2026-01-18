import pygame
pygame.init()
window = pygame.display.set_mode((700, 500))
window.fill((255 , 193, 254))
GREEN = (0,255,0)
pygame.draw.circle(window, GREEN, (300, 300), 100)
pygame.draw.circle(window, GREEN, (100,100), 70,50)
points = [(100, 400),(250, 150),(200,400)]
pygame.draw.polygon(window, GREEN, points, 5)
pygame.display.update()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()