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
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                    player.start_attack()
                elif event.key in (pg.K_w, pg.K_UP):
                    player.jump()

        camera_x, camera_y = camera_following_character(
            player, SCREEN_WIDTH, SCREEN_HEIGHT, MAP_WIDTH, MAP_HEIGHT, ZOOM
        )
        SCREEN.fill((0, 0, 0))
        key_movement()
        draw_map(tmx_data, camera_x, camera_y, ZOOM)
        spawn_character()
        move(player, dt, MAP_WIDTH)
        player.update(dt)
        player.draw(SCREEN, camera_x, camera_y, ZOOM)
        pg.display.flip()

if __name__ == "__main__":
    main()
