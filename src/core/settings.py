import pygame as pg
import pytmx

from pytmx.util_pygame import load_pygame

# Windows size
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# FPS game
FPS = 60

# Read map from .tmx
tmx_data = load_pygame(r"D:/Monster-Adventure/data/map/village.tmx")
# Map size
MAP_WIDTH = tmx_data.width * tmx_data.tilewidth
MAP_HEIGHT = tmx_data.height * tmx_data.tileheight

# Zoom camera
ZOOM = 0.25
# Camera
camera_x = 0
camera_y = max(0, MAP_HEIGHT - SCREEN_HEIGHT / ZOOM)
# Camera speed
CAMERA_SPEED = 500
# Limit camera position
camera_x = max(0, min(camera_x, max(0, MAP_WIDTH - SCREEN_WIDTH / ZOOM)))
camera_y = max(0, min(camera_y, max(0, MAP_HEIGHT - SCREEN_HEIGHT / ZOOM)))

# Delta time
Clock = pg.time.Clock()
dt = Clock.tick(FPS) / 1000

# Running game
RUN = True