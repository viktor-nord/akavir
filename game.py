import sys
import pygame

#sys.path.append('map2')
#from map import TileMap
import player
from settings import Settings
from player import Player

from pytmx.util_pygame import load_pygame

class Game():
    def __init__(self):
        self.screen_width = 800 # 1024/32 = 32
        self.screen_height = 480 # 800/32 = 25
        self.bg_color = (255,229,204)
        self.tile_size = 16
        self.base_tile_prop = {
            'id': -1, 'animated': 0, 'collide': 0, 'provide': '', 
            'require': '', 'source': '', 'trans': None, 'width': '32', 
            'height': '32', 'frames': []
        }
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

    def update_player(self):

        # center_x = (self.player.rect.x + self.player.player_size // 2) // self.player.player_size
        center_x = (self.player.rect.x + self.player.player_size // 2) // self.player.player_size
        center_y = (self.player.rect.y + self.player.player_size // 2) // self.player.player_size
        # surrounding = self.get_surrounding_collision(center_x, center_y)

        collision = self.try_get_prop(center_x, center_y, 6)['collide']
        collision_left = self.try_get_prop(center_x - 1, center_y, 6)['collide']
        collision_down = self.try_get_prop(center_x + 1, center_y + 1, 6)['collide']
        collision_up = self.try_get_prop(center_x, center_y - 1, 6)['collide']
        if self.player.moving_right and collision:
            self.player.moving_right = False
            self.player.rect.x -= self.player.speed
        if self.player.moving_left and collision:
            self.player.moving_left = False
            self.player.rect.x += self.player.speed
        if self.player.moving_up and collision:
            self.player.moving_up = False
            self.player.rect.y += self.player.speed
        if self.player.moving_down and collision:
            self.player.moving_down = False
            self.player.rect.y -= self.player.speed
        # if self.player.moving_right and surrounding['right']:
        #     self.player.moving_right = False

        # # surrounding = self.get_surrounding_tiles()
        # is_on_edge_x = self.player.rect.x % self.settings.tile_size == 0
        # is_on_edge_y = self.player.rect.y % self.settings.tile_size == 0
        # condition_right = False
        # condition_left = False
        # condition_up = False
        # condition_down = False
        # for i in range(len(self.tmxdata.layers)):
        #     if is_on_edge_x:
        #         if surrounding[i]['right']['collide'] == 1 or condition_right:
        #             self.player.moving_right = False
        #         if surrounding[i]['left']['collide'] == 1 or condition_left:
        #             self.player.moving_left = False
        #     # up down
        #     if is_on_edge_y:
        #         if surrounding[i]['top']['collide'] == 1 or condition_up:
        #             self.player.moving_up = False
        #         if surrounding[i]['bottom']['collide'] == 1 or condition_down:
        #             self.player.moving_down = False
        self.player.update()
    
    def get_surrounding_collision(self, x, y):
        obj = {
            'top': False,
            'bottom': False,
            'left': False,
            'right': False
        }
        for i in range(len(self.tmxdata.layers)):
            obj = {
                'top': self.try_get_prop(x, y-1, i)['collide'] == 1,
                'left': self.try_get_prop(x-1, y, i)['collide'] == 1,
                'right': self.try_get_prop(x+1, y, i)['collide'] == 1,
                'bottom': self.try_get_prop(x, y+1, i)['collide'] == 1,
            }
        return obj

    def update_player2(self):
        surrounding = self.get_surrounding_tiles2()
        is_on_edge_x = self.player.rect.x % self.settings.tile_size == 0
        is_on_edge_y = self.player.rect.y % self.settings.tile_size == 0
        condition_right = False
        condition_left = False
        condition_up = False
        condition_down = False
        for i in range(len(self.tmxdata.layers)):
            condition_right = self.player.rect.y / 16 > self.player.rect.y // 16 and surrounding[i]['bottom_right']['collide'] == 1
            condition_left = self.player.rect.y / 16 > self.player.rect.y // 16 and surrounding[i]['bottom_left']['collide'] == 1
            condition_up = self.player.rect.x / 16 > self.player.rect.x // 16 and surrounding[i]['top_right']['collide'] == 1
            condition_down = self.player.rect.x / 16 > self.player.rect.x // 16 and surrounding[i]['bottom_right']['collide'] == 1

            if self.player.rect.y / 16 > self.player.rect.y // 16 and surrounding[i]['bottom_right']['collide'] == 1:
                condition_right = True
            if self.player.rect.y / 16 > self.player.rect.y // 16 and surrounding[i]['bottom_left']['collide'] == 1:
                condition_left = True
            if self.player.rect.x / 16 > self.player.rect.x // 16 and surrounding[i]['top_right']['collide'] == 1:
                condition_up = True
            if self.player.rect.x / 16 > self.player.rect.x // 16 and surrounding[i]['bottom_right']['collide'] == 1:
                condition_down = True
        # left right
        for i in range(len(self.tmxdata.layers)):
            if is_on_edge_x:
                if surrounding[i]['right']['collide'] == 1 or condition_right:
                    self.player.moving_right = False
                if surrounding[i]['left']['collide'] == 1 or condition_left:
                    self.player.moving_left = False
            # up down
            if is_on_edge_y:
                if surrounding[i]['top']['collide'] == 1 or condition_up:
                    self.player.moving_up = False
                if surrounding[i]['bottom']['collide'] == 1 or condition_down:
                    self.player.moving_down = False
        self.player.update()
    
    def get_surrounding_tiles2(self):
        margin = 10
        x = self.player.rect.x // self.player.player_size
        y = self.player.rect.y // self.player.player_size
        arr = []
        for i in range(len(self.tmxdata.layers)):
            tile_grid = {
                'top_left': self.try_get_prop(x-1, y-1, i),
                'top': self.try_get_prop(x, y-1, i),
                'top_right': self.try_get_prop(x+1, y-1, i),
                'left': self.try_get_prop(x-1, y, i),
                'center': self.try_get_prop(x, y, i),
                'right': self.try_get_prop(x+1, y, i),
                'bottom_left': self.try_get_prop(x-1, y+1, i),
                'bottom': self.try_get_prop(x, y+1, i),
                'bottom_right': self.try_get_prop(x+1, y+1, i),
            }
            arr.append(tile_grid)
        return arr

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
        self.blit_all_tiles(self.tmxdata, 0, 4)
        self.player.blitme()
        self.blit_all_tiles(self.tmxdata, 5, 6)
        pygame.display.flip()
    
    def blit_all_tiles(self, tmxdata, start, end):
        for i, layer in enumerate(tmxdata):
            if i >= start and i <= end:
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
            self.screen.blit(tile[2], (x_pixel, y_pixel))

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