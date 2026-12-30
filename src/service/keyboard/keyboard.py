import pygame as pg

from src.core.settings import *

def key_movement():
    keys = pg.key.get_pressed()

    if keys[pg.K_a]:
        player.set_direction("left")

    elif keys[pg.K_d]:
        player.set_direction("right")

    if keys[pg.K_SPACE]:
        player.set_state("attack")
    else:
        player.set_state("idle")