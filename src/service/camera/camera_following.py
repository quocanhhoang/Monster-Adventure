import pygame as pg

from src.core.settings import *

def camera_following_character():
    keys = pg.key.get_pressed()
    if keys[pg.K_LEFT]:
        camera_x -= CAMERA_SPEED * dt
    if keys[pg.K_RIGHT]:
        camera_x += CAMERA_SPEED * dt
    if keys[pg.K_UP]:
        camera_y -= CAMERA_SPEED * dt
    if keys[pg.K_DOWN]:
        camera_y += CAMERA_SPEED * dt