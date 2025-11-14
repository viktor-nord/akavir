import pygame
from pygame.sprite import Sprite

class Player(Sprite):
    def __init__(self, game):
        super().__init__()
        self.settings = game.settings
        self.screen = game.screen
        self.screen_rect = game.screen.get_rect()
        self.player_size = self.settings.tile_size
        self.image = pygame.image.load('assets\player_with_border.bmp')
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
        speed = self.speed
        current_tile_x = self.rect.x // self.player_size
        current_tile_y = self.rect.y // self.player_size
        
        if self.moving_right:
            # speed = self.check_tile(1, tmxdata, 1)
            self.rect.x += speed
        if self.moving_left:
            # speed = self.check_tile(-1, tmxdata, 0)
            self.rect.x -= speed
        if self.moving_down:
            # speed = self.check_tile(1, tmxdata, 1)
            self.rect.y += speed
        if self.moving_up:
            # speed = self.check_tile(-1, tmxdata, 0)
            self.rect.y -= speed


    def check_tile(self, dir, tmxdata, bonus):
        tile_x = (self.rect.x + (self.speed * dir)) // 32 + bonus
        tile_y = (self.rect.y + (self.speed * dir)) // 32 + bonus
        prop = tmxdata.get_tile_properties(tile_x, tile_y, 0)
        if prop['collide'] == 1:
            return self.speed * -1
        else:
            return self.speed