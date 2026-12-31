import pygame as pg

from src.core.settings import CAMERA_SPEED

def camera_following_character(player, screen_width, screen_height, map_width, map_height, zoom):
    """Camera tự động theo nhân vật theo chiều ngang."""

    camera_x = (player.rect.centerx - screen_width / (2 * zoom))

    camera_y = player.rect.centery - screen_height / (2 * zoom)
    max_camera_x = max(0, map_width - screen_width / zoom)
    max_camera_y = max(0, map_height - screen_height / zoom)

    camera_x = max(0, min(camera_x, max_camera_x))
    camera_y = max(0, min(camera_y, max_camera_y))

    return camera_x, camera_y
