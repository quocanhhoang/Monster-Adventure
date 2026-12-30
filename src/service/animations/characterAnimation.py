import pygame as pg

from src.core.settings import *
from pathlib import Path

class Player:

    def __init__(self, x, y, FIGHTER_DIR):
        self.animations = {}
        # Tải hoạt ảnh hai hướng
        self.load_animation(
            "idle_left",
            FIGHTER_DIR / "idle" / "left"
        )

        self.load_animation(
            "idle_right",
            FIGHTER_DIR / "idle" / "right"
        )

        self.load_animation(
            "attack_left",
            FIGHTER_DIR / "attack" / "left"
        )

        self.load_animation(
            "attack_right",
            FIGHTER_DIR / "attack" / "right"
        )

        self.load_animation(
            "walk_left",
            FIGHTER_DIR / "walk" / "left"
        )

        self.load_animation(
            "walk_right",
            FIGHTER_DIR / "walk" / "right"
        )

        # Trạng thái nhân vật
        self.state = "idle"
        self.direction = "right"

        # Điều khiển hoạt ảnh
        self.frame_index = 0
        self.animation_timer = 0
        self.animation_speed = 0.12

        # Hình ảnh ban đầu
        self.image = self.animations["idle_right"][0]

        # Vị trí nhân vật
        self.rect = self.image.get_rect(
            midbottom=(x, y)
        )

        self.pos_x = float(self.rect.x)
        self.pos_y = float(self.rect.y)

    def load_animation(self, name, folder):

        images = []

        for file in sorted(Path(folder).glob("*.png")):

            image = pg.image.load(
                str(file)
            ).convert_alpha()

            images.append(image)

        if not images:
            raise FileNotFoundError(
                f"Không tìm thấy ảnh trong {folder}"
            )

        self.animations[name] = images

    def set_direction(self, direction):

        if direction in ("left", "right"):
            self.direction = direction

    def set_state(self, new_state):

        if new_state not in ("idle", "attack", "walk"):
            return

        if self.state != new_state:

            self.state = new_state
            self.frame_index = 0
            self.animation_timer = 0

    def update(self, dt):

        animation_name = (
            f"{self.state}_{self.direction}"
        )

        frames = self.animations[animation_name]

        self.animation_timer += dt

        while self.animation_timer >= self.animation_speed:

            self.animation_timer -= self.animation_speed

            self.frame_index = (
                self.frame_index + 1
            ) % len(frames)

            # if self.frame_index >= len(frames):
            #     self.frame_index = 0

        self.image = frames[self.frame_index]

    def draw(self, screen, camera_x, camera_y, zoom):

        PLAYER_SCALE = 3.2

        scaled_width = max(
            1,
            round(self.image.get_width() * zoom * PLAYER_SCALE)
        )

        scaled_height = max(
            1,
            round(self.image.get_height() * zoom * PLAYER_SCALE)
        )

        scaled_image = pg.transform.scale(
            self.image,
            (scaled_width, scaled_height)
        )

        # Tọa độ chân nhân vật trên màn hình
        foot_x = (
            self.rect.centerx - camera_x
        ) * zoom

        foot_y = (
            self.rect.bottom - camera_y
        ) * zoom

        # Căn chỉnh hình ảnh theo chân nhân vật
        draw_x = round(
            foot_x - scaled_width / 2
        )

        draw_y = round(
            foot_y - scaled_height
        )

        # Vẽ nhân vật
        screen.blit(
            scaled_image,
            (draw_x, draw_y)
        )

        # Debug vị trí chân nhân vật
        # pg.draw.circle(
        #     screen,
        #     (255, 0, 0),
        #     (round(foot_x), round(foot_y)),
        #     4
        # )