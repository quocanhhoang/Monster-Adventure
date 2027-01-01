from typing import Sequence

import pygame as pg
import pytmx

from src.service.map.map_handle import MapTransition


def draw_map(
    screen: pg.Surface,
    tmx_data: pytmx.TiledMap,
    camera_x: float,
    camera_y: float,
    zoom: float,
) -> None:
    if zoom <= 0:
        raise ValueError("Map zoom must be greater than zero")

    for layer in tmx_data.visible_layers:
        if not isinstance(layer, pytmx.TiledTileLayer):
            continue
        for x, y, image in layer.tiles():
            if image is None:
                continue

            draw_x = x * tmx_data.tilewidth - camera_x
            draw_y = (
                y * tmx_data.tileheight
                + tmx_data.tileheight
                - image.get_height()
                - camera_y
            )
            scaled_image = pg.transform.scale(
                image,
                (
                    max(1, round(image.get_width() * zoom)),
                    max(1, round(image.get_height() * zoom)),
                ),
            )
            screen.blit(
                scaled_image,
                (round(draw_x * zoom), round(draw_y * zoom)),
            )


def draw_transition_zones(
    screen: pg.Surface,
    transitions: Sequence[MapTransition],
    camera_x: float,
    camera_y: float,
    zoom: float,
    active_zone: MapTransition | None = None,
) -> None:
    if zoom <= 0:
        raise ValueError("Map zoom must be greater than zero")

    for zone in transitions:
        rect = pg.Rect(
            round((zone.rect.x - camera_x) * zoom),
            round((zone.rect.y - camera_y) * zoom),
            max(1, round(zone.rect.width * zoom)),
            max(1, round(zone.rect.height * zoom)),
        )
        color = (255, 210, 60) if zone is active_zone else (70, 170, 255)
        overlay = pg.Surface(rect.size, pg.SRCALPHA)
        overlay.fill((*color, 70))
        screen.blit(overlay, rect.topleft)
        pg.draw.rect(screen, color, rect, max(1, round(2 * zoom)))
