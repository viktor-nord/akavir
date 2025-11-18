import sys
from typing import Sequence
import pygame

#sys.path.append('map2')
#from map import TileMap
import player
from settings import Settings
from player import Player

from pytmx.util_pygame import load_pygame

class Game():
    def __init__(self):
        is_big = True
        self.screen_width = 800 # 1024/32 = 32
        self.screen_height = 480 # 800/32 = 25
        self.bg_color = (255,229,204)
        self.tile_size = 16
        if is_big:
            self.screen_width = 800 * 2 
            self.screen_height = 480 * 2
            self.tile_size = 16 * 2
        self.base_tile_prop = {
            'id': -1, 'animated': 0, 'collide': 0, 'provide': '', 
            'require': '', 'source': '', 'trans': None, 'width': '16', 
            'height': '16', 'frames': []
        }
        self.sequence = []
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height)
        )
        pygame.display.set_caption('Game')
        self.tmxdata = load_pygame("map3/real_map.tmx")
        self.counter = 0
        self.world_offset = [0,0]
        self.player = Player(self)

    def run(self):
        while True:
            self.check_events()
            self.update_player()
            self.counter = self.counter + 1 if self.counter < 60 else 0 
            self.clock.tick(60)
            self.update_screen()

    def is_colliding(self, dir):
        size = self.settings.tile_size
        x = self.player.rect.x + (size // 2)
        y = self.player.rect.y + (size // 2)
        extra = 10
        pos_x_1 = (x - extra) // size
        pos_x_2 = (x + extra) // size
        pos_y_1 = (y - extra) // size
        pos_y_2 = (y + extra) // size
        collision = False
        if dir == 'right':
            pos_x_1 = (x + extra) // size
        if dir == 'left':
            pos_x_2 = (x - extra) // size
        if dir == 'down':
            pos_y_1 = (y + extra) // size
        if dir == 'up':
            pos_y_2 = (y - extra) // size
        for i in range(len(self.tmxdata.layers)):
            if self.try_get_prop(pos_x_1, pos_y_1, i)['collide'] == 1:
                collision = True
            if self.try_get_prop(pos_x_2, pos_y_2, i)['collide'] == 1:
                collision = True
        return collision

    def is_colliding2(self, dir):
        pos_x = self.player.rect.x
        pos_y = self.player.rect.y
        size = self.settings.tile_size
        extra = 4
        if dir == 'right':
            pos_x = (pos_x + size - extra) // size
            pos_y = (pos_y + size // 2) // size
        elif dir == 'left':
            pos_x = (pos_x + extra - extra // 4) // size
            pos_y = (pos_y + size // 2) // size
        elif dir == 'up':
            pos_x = (pos_x + size // 2) // size
            pos_y = (pos_y + extra * 2) // size
        elif dir == 'down':
            pos_x = (pos_x + size // 2) // size
            pos_y = (pos_y + size // 2 + extra * 2) // size
        else:
            pos_x = (pos_x + size // 2) // size
            pos_y = (pos_y + size // 2) // size
        collision = False
        for i in range(len(self.tmxdata.layers)):
            if self.try_get_prop(pos_x, pos_y, i)['collide'] == 1:
                collision = True
        return collision
        
    def update_player(self):
        if self.player.moving_right and self.is_colliding('right'):
           self.player.rect.x -= self.player.speed
           self.player.moving_right = False
        if self.player.moving_left and self.is_colliding('left'):
           self.player.rect.x += self.player.speed
           self.player.moving_left = False
        if self.player.moving_up and self.is_colliding('up'):
           self.player.rect.y += self.player.speed
           self.player.moving_up = False
        if self.player.moving_down and self.is_colliding('down'):
           self.player.rect.y -= self.player.speed
           self.player.moving_down = False
        self.player.update()
    
    def try_get_prop(self, x, y, layer=0):
        try:
            properties = self.tmxdata.get_tile_properties(x, y, layer)
        except ValueError:
            properties = self.base_tile_prop
        if properties is None:
            properties = self.base_tile_prop
        # return properties['collide']
        return properties

    def update_screen(self):
        self.screen.fill(self.bg_color)
        self.blit_all_tiles(self.tmxdata)
        self.player.blitme()
        self.blit_all_overlay()
        pygame.display.flip()
    
    def blit_all_overlay(self):
        y_axe = self.player.rect.y // self.tile_size
        x_axe = self.player.rect.x // self.tile_size
        for i, layer in enumerate(self.tmxdata):
            for tile in layer.tiles():
                is_close_x = x_axe == tile[0] or x_axe + 1 == tile[0] or y_axe == tile[0] or y_axe + 1 == tile[0]
                if i > 4 and tile[1] * self.settings.tile_size > self.player.rect.y and is_close_x:
                    x_pixel = tile[0] * self.settings.tile_size + self.world_offset[0]
                    y_pixel = tile[1] * self.settings.tile_size + self.world_offset[1]
                    self.screen.blit(pygame.transform.scale(tile[2], (32, 32)), (x_pixel, y_pixel))

    def blit_all_tiles(self, tmxdata):
        for i, layer in enumerate(tmxdata):
            if i == 0:
                self.blit_map_tile(layer)
            if i == 1 and self.counter >= 30:
                self.blit_map_tile(layer)
            elif i > 1:
                self.blit_map_tile(layer)

    def blit_map_tile(self, layer):
        for tile in layer.tiles():
            x_pixel = tile[0] * self.settings.tile_size + self.world_offset[0]
            y_pixel = tile[1] * self.settings.tile_size + self.world_offset[1]
            self.screen.blit(pygame.transform.scale(tile[2], (32, 32)), (x_pixel, y_pixel))

    def check_events(self):
        for event in pygame.event.get():
            keys = pygame.key.get_pressed()
            self.player.moving_down = keys[pygame.K_DOWN]
            self.player.moving_up = keys[pygame.K_UP]
            self.player.moving_right = keys[pygame.K_RIGHT]
            self.player.moving_left = keys[pygame.K_LEFT]
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                center_x = (self.player.rect.x + self.player.player_size // 2) // self.player.player_size
                center_y = (self.player.rect.y + self.player.player_size // 2) // self.player.player_size
                surrounding = self.get_surrounding_collision(center_x, center_y)
                print(surrounding)
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                center_x = (self.player.rect.x + self.player.player_size // 2) // self.player.player_size
                center_y = (self.player.rect.y + self.player.player_size // 2) // self.player.player_size
                print(f'Player tile position: x={center_x}, y={center_y}')                
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_o:
                print(self.player.rect.y % self.settings.tile_size)


if __name__ == '__main__':
    game = Game()
    game.run()
    pygame.quit()