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
        self.screen_width = 1024 # 1024/32 = 32
        self.screen_height = 800 # 800/32 = 25
        self.bg_color = (255,229,204)
        self.tile_size = 32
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
        #self.map = TileMap(self.settings)
        self.tmxdata = load_pygame("map3/custom_map3.tmx")
        self.counter = 0
        
        self.world_offset = [0,0]
        self.player = Player(self)
        # p = self.tmxdata.get_tile_properties(0, 19, 2)
        self.amount_of_layers = 3

    def run(self):
        while True:
            self.check_events()
            self.update_player()
            # self.player.update(self.tmxdata)

            self.clock.tick(60)
            self.update_screen()

    def update_player(self):
        # tile_prop = self.get_tile_prop(self.tmxdata, self.player.rect.x, self.player.rect.x)
        tile_x = self.player.rect.x // 32
        tile_y = self.player.rect.y // 32
        properties = self.tmxdata.get_tile_properties(tile_x, tile_y, 0)

        surrounding = self.get_surrounding_tiles()
        right_collide = surrounding[0]['right']['collide']
        left_collide = surrounding[0]['left']['collide']
        top_collide = surrounding[0]['top']['collide']
        bottom_collide = surrounding[0]['bottom']['collide']
        is_on_edge_x = self.player.rect.x % self.settings.tile_size == 0
        is_on_edge_y = self.player.rect.y % self.settings.tile_size == 0
        not_on_edge_x = self.player.rect.x % self.settings.tile_size != 0
        not_on_edge_y = self.player.rect.y % self.settings.tile_size != 0


        # can not move right
        # collision to the right and is_on_edge


        # can move right





        # can_move_right = not_on_edge_x and right_collide == 0
        # self.player.moving_right = can_move_right if self.player.moving_right else False
        # self.player.update()

        # if self.player.moving_right:
        #     shit=0


        cant_move_right = surrounding[0]['right']['collide'] == 1 and is_on_edge_x
        en = (self.player.rect.y + self.player.player_size / 2) // 32
        tv = self.player.rect.y // 32
        is_little_above = (en > tv) and surrounding[0]['bottom_right']['collide'] == 1 
        en2 = (self.player.rect.y + self.player.player_size / 2) / 32
        tv2 = self.player.rect.y / 32
        is_little_below = (en2 > en) and surrounding[0]['top_right']['collide'] == 1

        if cant_move_right or is_little_above or is_little_below:
            self.player.moving_right = False
        else:
            self.player.moving_right = self.player.moving_right

        test = surrounding[0]['top_right']['collide'] == 1 or surrounding[0]['bottom_right']['collide'] == 1
        check_1 = right_collide == 1 and is_on_edge_x
        check_2 = test and is_on_edge_x
        self.player.update()
        # if self.player.moving_right:
        #     if check_1 or check_2:
        #         pass
        #     else:
        #         self.player.update()
        # if self.player.moving_left:
        #     if left_collide == 1 and is_on_edge_x:
        #         pass
        #     else:
        #         self.player.update()
        # if self.player.moving_up:
        #     if top_collide == 1 and is_on_edge_y:
        #         pass
        #     else:
        #         self.player.update()
        # if self.player.moving_down:
        #     if bottom_collide == 1 and is_on_edge_y:
        #         pass
        #     else:
        #         self.player.update()

        # if self.player.moving_left:
        #     self.player.update()
        # if self.player.moving_down:
        #     self.player.update()
        # if self.player.moving_up:
        #     self.player.update()
        
        # if properties['collide'] == 0:
        #     self.player.update()
    
    # def get_current_tile(self, layer=0):
    #     x = (self.player.rect.x + self.player.player_size/2) // self.player.player_size
    #     y = (self.player.rect.y + self.player.player_size/2) // self.player.player_size
    #     try:
    #         properties = self.tmxdata.get_tile_properties(x, y, layer)
    #     except ValueError:
    #         properties = self.base_tile_prop
    #     if properties is None:
    #         properties = self.base_tile_prop
    #     return properties
    
    def get_surrounding_tiles(self):
        # x = (self.player.rect.x + self.player.player_size / 2) // self.player.player_size
        # y = (self.player.rect.y + self.player.player_size / 2) // self.player.player_size
        x = self.player.rect.x // self.player.player_size
        y = self.player.rect.y // self.player.player_size
        arr = []
        for i in range(self.amount_of_layers):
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
        self.blit_all_tiles(self.tmxdata)
        self.player.blitme()
        pygame.display.flip()
    
    def blit_all_tiles(self, tmxdata):
        for i, layer in enumerate(tmxdata):
            if i == 0:
                pass
                self.blit_map_tile(layer)
            elif i == 1:
                self.blit_map_tile(layer)
            elif i == 2:
                if self.counter > 30:
                    self.blit_map_tile(layer)
        self.counter = self.counter + 1 if self.counter < 60 else 0

    def blit_map_tile(self, layer):
        for tile in layer.tiles():
            x_pixel = tile[0] * self.settings.tile_size + self.world_offset[0]
            y_pixel = tile[1] * self.settings.tile_size + self.world_offset[1]
            self.screen.blit(tile[2], (x_pixel, y_pixel))


    # def get_tile_prop(self, tmxdata, x, y):
    #     world_x = x - self.world_offset[0]
    #     world_y = y - self.world_offset[1]
    #     tile_x = world_x // self.settings.tile_size
    #     tile_y = world_y // self.settings.tile_size
    #     try:
    #         properties = tmxdata.get_tile_properties(tile_x, tile_y, 0)
    #     except ValueError:
    #         properties = self.base_tile_prop
    #     if properties is None:
    #         properties = self.base_tile_prop
    #     return properties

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
                layers = self.get_surrounding_tiles()
                print(f'layers is: {layers}')
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                en = (self.player.rect.y + self.player.player_size / 2) // 32
                tv = self.player.rect.y // 32
                is_little_above = en > tv
                en2 = (self.player.rect.y + self.player.player_size / 2) / 32
                tv2 = self.player.rect.y / 32
                is_little_below = en2 > en
                print(f'{en2} - {tv2}')

if __name__ == '__main__':
    game = Game()
    game.run()
    pygame.quit()