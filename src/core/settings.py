import pygame as pg
import pytmx

from pathlib import Path
from pytmx.util_pygame import load_pygame
from src.service.animations.characterAnimation import Player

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

# Collision rectangles exported from the TMX Collision object layer.
SOLID_OBJECTS = []
for obj in tmx_data.objects:
    if obj.type != "Solid" or obj.width <= 0 or obj.height <= 0:
        continue
    SOLID_OBJECTS.append({
        "rect": pg.Rect(round(obj.x), round(obj.y), round(obj.width), round(obj.height)),
        "passable": bool(obj.properties.get("passable", False)),
    })
SOLID_RECTS = [obj["rect"] for obj in SOLID_OBJECTS if not obj["passable"]]

# Zoom camera
ZOOM = 0.5
# Camera
camera_x = 0
camera_y = max(0, MAP_HEIGHT - SCREEN_HEIGHT / ZOOM)
# Camera speed
CAMERA_SPEED = 500
# Limit camera position
camera_x = max(0, min(camera_x, max(0, MAP_WIDTH - SCREEN_WIDTH / ZOOM)))
camera_y = max(0, min(camera_y, max(0, MAP_HEIGHT - SCREEN_HEIGHT / ZOOM)))
# Camera mode
CAMERA_MODE = "follow"

# Delta time (updated by the main loop each frame)
Clock = pg.time.Clock()
dt = 0.0

# Running game
RUN = True

FIGHTER_DIR = Path(
    r"D:\Monster-Adventure\assets\sprites\characters\fighter"
)

# Player spawn position
spawn_x = 748
spawn_y = 2622
player = Player(spawn_x, spawn_y, FIGHTER_DIR)

PLAYER_SPEED = 500 # movement speed (pixel/s)
