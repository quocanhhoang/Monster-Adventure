import pygame as pg
import pytmx

from pytmx.util_pygame import load_pygame
from src.core.settings import *

# def check_spawn():
#     spawn_screen_x = int(
#         (spawn_x - camera_x) * ZOOM
#     )

#     spawn_screen_y = int(
#         (spawn_y - camera_y) * ZOOM
#     )

#     pg.draw.circle(
#         SCREEN,
#         (0, 255, 0),
#         (spawn_screen_x, spawn_screen_y),
#         8
#     )

# def check_map():
#     ground_y = 2623

#     screen_ground_y = round(
#         (ground_y - camera_y) * ZOOM
#     )

#     pg.draw.line(
#         SCREEN,
#         (0, 255, 255),
#         (0, screen_ground_y),
#         (SCREEN_WIDTH, screen_ground_y),
#         2
#     )

# def check_player():
#     print("===== DEBUG POSITION =====")

#     print("Player bottom:", player.rect.bottom)

#     print("Camera X:", camera_x)
#     print("Camera Y:", camera_y)

#     print("Zoom:", ZOOM)

#     print(
#         "Player Screen Y:",
#         (player.rect.bottom - camera_y) * ZOOM
#     )

#     print(
#         "Ground Screen Y:",
#         (2623 - camera_y) * ZOOM
#     )