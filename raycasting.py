import pygame as pg
import math
from settings import *


class RayCasting:
    def __init__(self, game):
        self.game = game

    def ray_cast(self):
        screen = self.game.screen
        world_map = self.game.map.world_map
        ox, oy = self.game.player.pos
        x_map, y_map = self.game.player.map_pos

        ray_angle = self.game.player.angle - HALF_FOV + 0.0001
        for ray in range(NUM_RAYS):
            sin_a = math.sin(ray_angle)
            cos_a = math.cos(ray_angle)

            # --- Horizontal intersections ---
            if sin_a == 0:
                depth_hor = float('inf')
            else:
                y_hor, dy = (y_map + 1, 1) if sin_a > 0 else (y_map - 1e-6, -1)
                depth_hor = (y_hor - oy) / sin_a
                x_hor = ox + depth_hor * cos_a
                delta_depth = dy / sin_a
                dx = delta_depth * cos_a

                for _ in range(MAX_DEPTH):
                    tile_hor = int(x_hor), int(y_hor)
                    if tile_hor in world_map:
                        break
                    x_hor += dx
                    y_hor += dy
                    depth_hor += delta_depth

            # --- Vertical intersections ---
            if cos_a == 0:
                depth_vert = float('inf')
            else:
                x_vert, dxv = (x_map + 1, 1) if cos_a > 0 else (x_map - 1e-6, -1)
                depth_vert = (x_vert - ox) / cos_a
                y_vert = oy + depth_vert * sin_a
                delta_depth = dxv / cos_a
                dyv = delta_depth * sin_a

                for _ in range(MAX_DEPTH):
                    tile_vert = int(x_vert), int(y_vert)
                    if tile_vert in world_map:
                        break
                    x_vert += dxv
                    y_vert += dyv
                    depth_vert += delta_depth

            # Choose closer wall hit
            depth = depth_vert if depth_vert < depth_hor else depth_hor

            # Remove fishbowl effect
            depth *= math.cos(self.game.player.angle - ray_angle)

            # Projection
            proj_height = SCREEN_DIST / (depth + 0.0001)

            # Simple distance-based shading
            shade = 255 / (1 + depth ** 5 * 0.00002)
            color = (shade, shade, shade)

            # Draw the vertical wall slice
            pg.draw.rect(
                screen,
                color,
                (ray * SCALE, HALF_HEIGHT - proj_height // 2, SCALE, proj_height),
            )

            ray_angle += DELTA_ANGLE

    def update(self):
        self.ray_cast()
