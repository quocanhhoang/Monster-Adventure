import pygame as pg

from pathlib import Path

# Windows size
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# FPS game
FPS = 60

MAP_DIRECTORY = Path(__file__).resolve().parents[2] / "data" / "map"
PLAYER_PANEL_DIR = Path(__file__).resolve().parents[2] / "assets" / "ui" / "player_panel"
PLAYER_SAVE_FILE = Path(__file__).resolve().parents[2] / "data" / "player_stats.json"

# Zoom camera
ZOOM = 0.5
# Camera speed
CAMERA_SPEED = 500
# Camera mode
CAMERA_MODE = "follow"

# Game clock
Clock = pg.time.Clock()

FIGHTER_DIR = Path(
    r"D:\Monster-Adventure\assets\sprites\characters\fighter"
)

PLAYER_SPEED = 500 # movement speed (pixel/s)
