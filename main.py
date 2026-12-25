import pygame
import os

class Pers(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        name_pref = 'character_green_'
        self.images = {
            'right': {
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
            },
            'left': {
                'climb': [
                    pygame.transform.flip(pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'climb_a.png')), 0.5), True, False),
                    pygame.transform.flip(pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'climb_b.png')), 0.5), True, False),
                ],
                'walk': [
                    pygame.transform.flip(pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'walk_a.png')), 0.5), True, False),
                    pygame.transform.flip(pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'walk_b.png')), 0.5), True, False),
                ],
                'idle': pygame.transform.flip(pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'idle.png')), 0.5), True, False),
                'duck': pygame.transform.flip(pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'duck.png')), 0.5), True, False),
                'hit': pygame.transform.flip(pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'hit.png')), 0.5), True, False),
                'jump': pygame.transform.flip(pygame.transform.scale_by(pygame.image.load(os.path.join(char_dir, name_pref + 'jump.png')), 0.5), True, False),
            },
        }
        self.mode = 'idle'
        self.direction = 'right'
        self.frame_number = 0
        self.image = self.images[self.direction][self.mode]
        self.last_animation = pygame.time.get_ticks()
        # self.image = pygame.surface.Surface((20, 20), 0, 32)
        # self.image.fill((255, 255, 0))
        self.rect = self.image.get_rect()
        self.rect.center = (400, 300)
        all_sprites.add(self)

    def update(self):
        key_pressed = pygame.key.get_pressed()
        if any(key_pressed[i] for i in (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_UP, pygame.K_DOWN)):
            if key_pressed[pygame.K_LEFT]:
                self.mode = 'walk'
                self.direction = 'left'
                self.rect.centerx -= 2
            if key_pressed[pygame.K_RIGHT]:
                self.mode = 'walk'
                self.direction = 'right'
                self.rect.centerx += 2
            if key_pressed[pygame.K_UP]:
                self.mode = 'climb'
                self.rect.centery -= 1
            if key_pressed[pygame.K_DOWN]:
                self.mode = 'climb'
                self.rect.centery += 1
            now = pygame.time.get_ticks()
            if now - self.last_animation > animation_rate:
                self.frame_number = (self.frame_number + 1) % 2
                self.image = self.images[self.direction][self.mode][self.frame_number]
                self.last_animation = now
        else:
            self.mode = 'idle'
            self.image = self.images[self.direction][self.mode]

class Tile(pygame.sprite.Sprite):
    def __init__(self, _type, coords):
        pygame.sprite.Sprite.__init__(self)
        img_dir = os.path.join(app_dir, 'Sprites', 'Tiles', 'Default')
        names = {
            'g': 'terrain_grass_block_top.png',
            'l': 'ladder_middle.png'
        }
        self.image = pygame.transform.scale_by(pygame.image.load(os.path.join(img_dir, names[_type])), 0.5)
        self.rect = self.image.get_rect()
        self.rect.topleft = coords
        all_sprites.add(self)

app_dir = os.path.dirname(__file__)
char_dir = os.path.join(app_dir, 'Sprites', 'Characters', 'Default')
animation_rate = 100

pygame.init()

screen = pygame.display.set_mode((960, 640), 0, 32)
pygame.display.set_caption('Платформер')

FPS = 30
clock = pygame.time.Clock()

all_sprites = pygame.sprite.Group()
pers = Pers()
Tile('g', (700, 300))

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