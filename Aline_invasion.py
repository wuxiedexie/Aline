import sys
import pygame
from settings import Settings
from ship import Ship
class AlienInvasion:

    def __init__(self):
        pygame.init()
        self.Settings = Settings()
        self.screen = pygame.display.set_mode((self.Settings.screen_width, self.Settings.screen_height))
        pygame.display.set_caption("Aline Invasion")
        self.bg_color = self.Settings.bg_color

        self.ship = Ship(self)


    def run_game(self):
        """开始游戏循环主体"""
        while True:
            self._check_events()
            self.ship.update()
            self._update_screen()

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = True
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = True
            elif event.type == pygame.KEYUP:
                self.ship.moving_right = False
                self.ship.moving_left = False



    def _update_screen(self):
        self.screen.fill(self.bg_color)
        self.ship.blitme()

        pygame.display.flip()

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()