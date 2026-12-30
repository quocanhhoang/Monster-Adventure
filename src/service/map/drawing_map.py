import pygame as pg
import pytmx

from src.core.settings import *

def draw_map(tmx_data, camera_x, camera_y, ZOOM):
    for layer in tmx_data.visible_layers:
        if isinstance(layer, pytmx.TiledTileLayer):
            for x, y, image in layer.tiles():
                if image:
                    draw_x = x * tmx_data.tilewidth - camera_x

                    draw_y = (
                        y * tmx_data.tileheight
                        + tmx_data.tileheight
                        - image.get_height()
                        - camera_y
                    )

                # Tính kích thước hình ảnh sau khi zoom
                new_width = max(1, int(image.get_width() * ZOOM))
                new_height = max(1, int(image.get_height() * ZOOM))

                scaled_image = pg.transform.scale(
                    image,
                    (new_width, new_height)
                )

                SCREEN.blit(
                    scaled_image,
                    (
                        int(draw_x * ZOOM),
                        int(draw_y * ZOOM)
                    )
                )