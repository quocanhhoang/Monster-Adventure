# import pygame as pg

# from src.core.settings import *

# def camera_following_character():
#     keys = pg.key.get_pressed()
#     if keys[pg.K_LEFT]:
#         camera_x -= CAMERA_SPEED * dt
#     if keys[pg.K_RIGHT]:
#         camera_x += CAMERA_SPEED * dt
#     if keys[pg.K_UP]:
#         camera_y -= CAMERA_SPEED * dt
#     if keys[pg.K_DOWN]:
#         camera_y += CAMERA_SPEED * dt

import pygame as pg

from src.core.settings import CAMERA_SPEED

def camera_following_character(player, screen_width, map_width, zoom):
    """Camera tự động theo nhân vật theo chiều ngang."""

    camera_x = (player.rect.centerx - screen_width / (2 * zoom))

    max_camera_x = max(0, map_width - screen_width / zoom)

    camera_x = max(0, min(camera_x, max_camera_x))

    return camera_x