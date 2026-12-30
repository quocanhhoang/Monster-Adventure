import pygame as pg
import pytmx
import src.core.settings as settings

from pytmx.util_pygame import load_pygame
from src.core.settings import *
from src.service.camera.camera_following import *
from src.service.map.drawing_map import *
from src.service.characters.characterSpawnPoint import *
from src.service.keyboard.keyboard import *
from src.service.map.map_handle import *
from src.service.movement.movement import move

def main(RUN=True):
    while RUN:
        dt = settings.Clock.tick(settings.FPS) / 1000.0
        for event in pg.event.get():
            if event.type == pg.QUIT:
                RUN = False

        camera_x = camera_following_character(player, SCREEN_WIDTH, MAP_WIDTH, ZOOM)
        SCREEN.fill((0, 0, 0))
        key_movement()
        draw_map(tmx_data, camera_x, camera_y, ZOOM)
        # check_spawn()
        # check_map()
        spawn_character()
        move(player, dt, MAP_WIDTH)
        player.update(dt)
        print(
            "State:", player.state,
            "| Frame:", player.frame_index,
            "| Timer:", round(player.animation_timer, 3),
            "| dt:", round(dt, 4)
        )
        player.draw(SCREEN, camera_x, camera_y, ZOOM)
        pg.display.flip()

if __name__ == "__main__":
    main()
