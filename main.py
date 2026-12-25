import pygame
import os

class Pers(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        name_pref = 'character_green_'
        self.images = {
            'climb': [
                pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'climb_a.png')), 0.5),
                pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'climb_b.png')), 0.5),
            ],
            'walk': [
                pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'walk_a.png')), 0.5),
                pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'walk_b.png')), 0.5),
            ],
            'idle': pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'idle.png')), 0.5),
            'duck': pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'duck.png')), 0.5),
            'hit': pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'hit.png')), 0.5),
            'jump': pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'jump.png')), 0.5),
        }
        self.mode = 'walk'
        self.frame_number = 0
        self.image = self.images[self.mode][self.frame_number]
        self.last_animation = pygame.time.get_ticks()
        # self.image = pygame.surface.Surface((20, 20), 0, 32)
        # self.image.fill((255, 255, 0))
        self.rect = self.image.get_rect()
        self.rect.center = (400, 300)
        all_sprites.add(self)

    def update(self):
        key_pressed = pygame.key.get_pressed()
        if key_pressed[pygame.K_LEFT]:
            self.mode = 'walk'
            self.rect.centerx -= 2
            now = pygame.time.get_ticks()
            if now - self.last_animation > animation_rate:
                self.frame_number = (self.frame_number + 1) % 2
                self.image = self.images[self.mode][self.frame_number]
                self.last_animation = now
        if key_pressed[pygame.K_RIGHT]:
            self.mode = 'walk'
            self.rect.centerx += 2
            now = pygame.time.get_ticks()
            if now - self.last_animation > animation_rate:
                self.frame_number = (self.frame_number + 1) % 2
                self.image = self.images[self.mode][self.frame_number]
                self.last_animation = now
        if key_pressed[pygame.K_UP]:
            self.mode = 'climb'
            self.rect.centery -= 1
            now = pygame.time.get_ticks()
            if now - self.last_animation > animation_rate:
                self.frame_number = (self.frame_number + 1) % 2
                self.image = self.images[self.mode][self.frame_number]
                self.last_animation = now
        if key_pressed[pygame.K_DOWN]:
            self.mode = 'climb'
            self.rect.centery += 1
            now = pygame.time.get_ticks()
            if now - self.last_animation > animation_rate:
                self.frame_number = (self.frame_number + 1) % 2
                self.image = self.images[self.mode][self.frame_number]
                self.last_animation = now

app_dir = os.path.dirname(__file__)
char_dir = os.path.join(app_dir, 'Sprites', 'Characters', 'Default')
animation_rate = 100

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