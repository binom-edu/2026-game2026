import pygame


class Pers(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.surface.Surface((20, 20), 0, 32)
        self.image.fill((255, 255, 0))
        self.rect = self.image.get_rect()
        self.rect.center = (400, 300)
        all_sprites.add(self)

    def update(self):
        key_pressed = pygame.key.get_pressed()
        if key_pressed[pygame.K_LEFT]:
            self.rect.centerx -= 1
        if key_pressed[pygame.K_RIGHT]:
            self.rect.centerx += 1


pygame.init()

screen = pygame.display.set_mode((800, 600), 0, 32)
pygame.display.set_caption('Платформер')

FPS = 30
clock = pygame.time.Clock()

all_sprites = pygame.sprite.Group()
pers = Pers()


game_on = True
while game_on:
    clock.tick(FPS)
    # events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_on = False
    # updates
    all_sprites.update()

    # render
    screen.fill((0, 0, 0))
    all_sprites.draw(screen)
    pygame.display.flip()


pygame.quit()