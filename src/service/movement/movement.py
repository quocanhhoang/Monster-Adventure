import pygame as pg

from src.core.settings import *
from src.service.map.map_handle import SolidObject


def move(
    player,
    dt: float,
    map_width: int,
    map_height: int,
    solid_objects: tuple[SolidObject, ...],
) -> pg.Rect:
    keys = pg.key.get_pressed()

    dx = 0

    if keys[pg.K_a]:
        dx -= 1
    if keys[pg.K_d]:
        dx += 1

    # Cập nhật hướng nhân vật
    if dx < 0:
        player.set_direction("left")
    elif dx > 0:
        player.set_direction("right")

    # Tấn công có ưu tiên cao hơn trạng thái di chuyển.
    if player.state in ("attack", "jump"):
        pass
    elif dx != 0:
        player.set_state("walk")
    else:
        player.set_state("idle")

    # Cập nhật tọa độ
    previous_rect = player.rect.copy()
    player.pos_x += dx * PLAYER_SPEED * dt
    player.rect.x = round(player.pos_x)

    # Giới hạn trong bản đồ
    player.rect.left = max(
        0,
        player.rect.left
    )
    player.rect.right = min(
        map_width,
        player.rect.right
    )

    for obj in solid_objects:
        if obj.passable:
            continue
        obstacle = obj.rect
        if player.rect.colliderect(obstacle):
            if dx > 0 and previous_rect.right <= obstacle.left:
                player.rect.right = obstacle.left
            elif dx < 0 and previous_rect.left >= obstacle.right:
                player.rect.left = obstacle.right

    # Đồng bộ lại vị trí
    player.pos_x = float(player.rect.x)
    player.update_vertical(dt, solid_objects, map_height)
    return previous_rect
