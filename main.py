import pygame as pg
import pytmx
import src.core.settings as settings

from pytmx.util_pygame import load_pygame
from src.core.settings import *
from src.service.camera.camera_following import *
from src.service.map.drawing_map import *

def main(RUN=True):
    while RUN:
        settings.Clock.tick(settings.FPS)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                RUN = False

        camera_following_character()
        draw_map(tmx_data, camera_x, camera_y, ZOOM)
        pg.display.flip()

if __name__ == "__main__":
    main()

