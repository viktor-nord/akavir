import sys
import pygame

class Game():
    def __init__(self):
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (14,14,95)
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height)
        )
        pygame.display.set_caption('Game')
    
    def run(self):
        while True:
            self.check_events()
            self.update_screen()
            pygame.display.flip()

    def update_screen(self):
        self.screen.fill(self.bg_color)

    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()


if __name__ == '__main__':
    game = Game()
    game.run()
    pygame.quit()