import sys
import pygame
from pygame.sprite import Sprite
from enum import Enum

class TilePosIndex(Enum):
    center = {"x": 13*8, "y": 4*8}
    topRight = {'x': 12*8, 'y': 3*8}
    top = {'x': 13*8, 'y': 3*8}
    topLeft = {'x': 14*8, 'y': 3*8}
    left = {'x': 12*8, 'y': 4*8}
    right = {'x': 14*8, 'y': 4*8}
    bottomLeft = {'x': 12*8, 'y': 5*8}
    bottom = {'x': 13*8, 'y': 5*8}
    bottomRight = {'x': 14*8, 'y': 5*8}
    
    turnTopLeft = {'x': 12*8, 'y': 6*8}
    turnTopRight = {'x': 13*8, 'y': 6*8}
    turnBottomLeft = {'x': 12*8, 'y': 7*8}
    turnBottomRight = {'x': 13*8, 'y': 7*8}
    turnTopLeftBottomRight = {'x': 14*8, 'y': 6*8}
    turnTopRightBottomLeft = {'x': 14*8, 'y': 7*8}

    grass = {'x': 8, 'y': 8}

tile_pos_list = [
    TilePosIndex.center.value,
    TilePosIndex.topRight.value,
    TilePosIndex.top.value,
    TilePosIndex.topLeft.value,
    TilePosIndex.left.value,
    TilePosIndex.right.value,
    TilePosIndex.bottomLeft.value,
    TilePosIndex.bottom.value,
    TilePosIndex.bottomRight.value,
    TilePosIndex.turnTopLeft.value,
    TilePosIndex.turnTopRight.value,
    TilePosIndex.turnBottomLeft.value,
    TilePosIndex.turnBottomRight.value,
    TilePosIndex.turnTopLeftBottomRight.value,
    TilePosIndex.turnTopRightBottomLeft.value,
    TilePosIndex.grass.value
]

class Tile(Sprite):
    def __init__(self, image, type, x, y):
        super().__init__()
        self.tile_set_image = pygame.image.load(image)
        self.type = tile_pos_list[type]
        self.image_tile_size = 8
        self.game_tile_size = 32
        self.image = self.get_image()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def get_image(self):
        s = self.game_tile_size
        sheet = pygame.Surface((self.image_tile_size, self.image_tile_size))
        img = self.tile_set_image        
        sheet.blit(img, (0,0), (self.type['x'], self.type['y'], s, s))
        sheet = pygame.transform.scale(sheet, (s, s))
        sheet.set_colorkey((0,0,0))
        return sheet

class TileMap():
    def __init__(self):

        self.map_grid = [
            [1,2,2,2,3],
            [4,0,0,0,5],
            [4,0,0,0,5],
            [4,0,0,0,5],
            [6,7,7,7,8],
        ]
        self.image_tile_size = 8
        self.game_tile_size = 32
        self.map = self.get_map()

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
        self.screen_width = 1024 # 1024/32 = 32
        self.screen_height = 800 # 800/32 = 25
        self.bg_color = (255,229,204)
        self.tile_size = 32
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height)
        )
        pygame.display.set_caption('Game')
        self.map = TileMap()
    
    def run(self):
        #print(tile_pos_list2[0].value)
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
        pygame.display.flip()

    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()


if __name__ == '__main__':
    game = Game()
    game.run()
    pygame.quit()