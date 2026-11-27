import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600), 0, 32)
pygame.display.set_caption('Платформер')

FPS = 30
clock = pygame.time.Clock()

game_on = True
while game_on:
    clock.tick(FPS)
    # events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_on = False
    # updates
    # render

pygame.quit()