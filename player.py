import pygame
from pygame.sprite import Sprite

class Player(Sprite):
    def __init__(self, game):
        super().__init__()
        self.settings = game.settings
        self.screen = game.screen
        self.screen_rect = game.screen.get_rect()
        self.player_size = self.settings.tile_size
        self.image = pygame.transform.scale(pygame.image.load('assets\idle_border.bmp'), (self.settings.tile_size,self.settings.tile_size))
        self.rect = self.image.get_rect()
        self.rect.center = self.screen_rect.center
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False
        self.speed = 1
        self.inventory = []
    
    def blitme(self):
        self.screen.blit(self.image, self.rect)
    
    def update(self):
        if self.moving_right:
            self.rect.x += self.speed
        if self.moving_left:
            self.rect.x -= self.speed
        if self.moving_down:
            self.rect.y += self.speed
        if self.moving_up:
            self.rect.y -= self.speed
