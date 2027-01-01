import pygame as pg


def key_movement(player):
    keys = pg.key.get_pressed()

    if keys[pg.K_a]:
        player.set_direction("left")

    elif keys[pg.K_d]:
        player.set_direction("right")
