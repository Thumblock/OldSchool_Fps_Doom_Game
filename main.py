import pygame as pg
import sys
from settings import *
from map import Map
from player import Player
from raycasting import RayCasting


class Game:
    def __init__(self):
        pg.init()
        self.screen = pg.display.set_mode(RES)
        self.clock = pg.time.Clock()
        self.delta_time = 1
        self.show_minimap = True
        self.new_game()

    def new_game(self):
        self.map = Map(self)
        self.player = Player(self)
        self.raycasting = RayCasting(self)

    def update(self):
        # Player movement first, then draw 3D view for the new position
        self.player.update()
        self.raycasting.update()  # draws the 3D columns

        # Optional debug overlay: mini-map + player
        if self.show_minimap:
            self.map.draw()
            self.player.draw()

        pg.display.flip()
        self.delta_time = self.clock.tick(FPS)
        pg.display.set_caption(f'{self.clock.get_fps():.1f}')

    def draw(self):
        # Clear frame and paint a simple ceiling/floor
        self.screen.fill((30, 30, 30))  # ceiling
        pg.draw.rect(self.screen, (60, 60, 60), (0, HALF_HEIGHT, WIDTH, HALF_HEIGHT))  # floor

    def check_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    pg.quit()
                    sys.exit()
                if event.key == pg.K_m:
                    self.show_minimap = not self.show_minimap

    def run(self):
        while True:
            self.check_events()
            self.draw()   # clear the screen first
            self.update()


if __name__ == '__main__':
    game = Game()
    game.run()
