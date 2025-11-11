import sys
import pygame
from pygame.sprite import Sprite
import csv
import os

class Tile(Sprite):
    def __init__(self, image, type, x, y):
        super().__init__()
        self.tile_set_image = pygame.image.load(image)
        self.type = type
        self.image_tile_size = 8
        self.game_tile_size = 32
        self.image = self.get_image()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def get_image(self):
        sheet = pygame.Surface((self.image_tile_size, self.image_tile_size))
        img = self.tile_set_image
        if self.type == 0:
            type_pos_x = 8
            type_pos_y = 8
        else:
            type_pos_x = 8*5
            type_pos_y = 8
        
        sheet.blit(
            img, 
            (0,0), 
            (type_pos_x, type_pos_y, self.game_tile_size, self.game_tile_size)
        )
        sheet = pygame.transform.scale(sheet, (self.game_tile_size, self.game_tile_size))
        sheet.set_colorkey((0,0,0))
        return sheet

#    def draw(self, surface):
#        surface.blit(self.image, (self.rect.x, self.rect.y))

class TileMap():
    def __init__(self):
        self.map_grid = [
            [0,1,0,0,0],
            [0,0,0,1,0],
            [0,0,0,1,0],
            [0,0,0,1,0],
            [0,0,1,0,0],
        ]
        self.image_tile_size = 8
        self.game_tile_size = 32
        self.map = self.get_map()

    def get_map2(self):
        return pygame.image.load('assets/tiles_map.png')

    def get_map(self):
        map = []
        y_axe = 0
        x_axe = 0
        for yi, y in enumerate(self.map_grid):
            for xi, x in enumerate(y):
                tile = Tile('assets/tiles_map.png', x, xi * self.game_tile_size, yi * self.game_tile_size)
                map.append(tile)
            y_axe += self.game_tile_size
        return map

class Game():
    def __init__(self):
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (255,229,204)
        self.tile_size = 32
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height)
        )
        pygame.display.set_caption('Game')
        #self.tiles = self.get_tiles()
        #self.gg = self.create_rect_gg()
        self.map = TileMap()
    
    def run(self):
        while True:
            self.check_events()
            self.update_screen()
            
    def create_rect_gg(self):
        width = self.tile_size
        height = self.tile_size
        border = 2
        color = (255,229,204)
        border_color = (0,0,0)
        surf = pygame.Surface((width+border*2, height+border*2), pygame.SRCALPHA)
        pygame.draw.rect(surf, color, (border, border, width, height), 0)
        for i in range(1,border):
            pygame.draw.rect(surf, border_color, (border-i, border-i, width+5, height+5), 1)
        return surf

    def update_screen(self):
        self.screen.fill(self.bg_color)
        for tile in self.map.map:
            self.screen.blit(tile.image, (tile.rect.x, tile.rect.y))
#        self.screen.blit(self.gg, (0,0))
        #pygame.draw.rect(self.screen, (100,100,100), pygame.Rect(0, 0, 8, 8))
        pygame.draw.rect(self.screen, (100,100,100), pygame.Rect(200, 0, 32, 32))
        pygame.draw.rect(self.screen, (100,100,100), pygame.Rect(0, 50, 32, 32))
        pygame.display.flip()

    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()


if __name__ == '__main__':
    game = Game()
    game.run()
    pygame.quit()