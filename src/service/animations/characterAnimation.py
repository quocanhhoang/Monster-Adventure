import pygame as pg
from pathlib import Path
from typing import Sequence

from src.service.map.map_handle import SolidObject
from src.service.characters.player_stats import PlayerStats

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
        self.load_animation("jump_left", FIGHTER_DIR / "jump" / "left")
        self.load_animation("jump_right", FIGHTER_DIR / "jump" / "right")

        # Trạng thái nhân vật
        self.state = "idle"
        self.direction = "right"
        self.stats = PlayerStats()

        # Điều khiển hoạt ảnh
        self.frame_index = 0
        self.animation_timer = 0
        self.animation_speed = 0.12
        self.attack_finished = False
        self.ground_y = float(y)
        self.velocity_y = 0.0
        self.is_jumping = False

        # Hình ảnh ban đầu
        self.image = self.animations["idle_right"][0]

        # Vị trí nhân vật
        self.rect = self.image.get_rect(
            midbottom=(x, y)
        )

        self.pos_x = float(self.rect.x)
        self.pos_y = float(self.rect.y)

    def save_stats(self, path):
        self.stats.save(path)

    def load_stats(self, path):
        self.stats = PlayerStats.load(path)

    def _stat_property(name):
        return property(lambda self: getattr(self.stats, name),
                        lambda self, value: setattr(self.stats, name, value))

    hp = _stat_property("hp")
    max_hp = _stat_property("max_hp")
    mp = _stat_property("mp")
    max_mp = _stat_property("max_mp")
    exp = _stat_property("exp")
    exp_to_next = _stat_property("exp_to_next")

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

        if new_state not in ("idle", "attack", "walk", "jump"):
            return

        if self.state == new_state:
            return

        self.state = new_state
        self.frame_index = 0
        self.animation_timer = 0

    def start_attack(self):
        if self.state == "attack":
            return False
        self.attack_finished = False
        self.set_state("attack")
        return True

    def jump(self):
        if self.is_jumping:
            return False
        self.is_jumping = True
        self.velocity_y = -1900.0
        self.set_state("jump")
        return True

    def update_vertical(
        self,
        dt: float,
        solid_objects: Sequence[SolidObject],
        map_height: int,
    ) -> None:
        """Apply gravity and land on the first Solid surface below the player."""
        previous_bottom = self.rect.bottom
        was_falling = self.velocity_y >= 0

        # A player that walks off a platform starts falling automatically.
        supported = any(
            self.rect.right > surface.left
            and self.rect.left < surface.right
            and abs(self.rect.bottom - surface.top) <= 1
            for obj in solid_objects
            if not obj.passable
            for surface in [obj.rect]
        )
        supported = supported or self.rect.bottom >= map_height
        if not self.is_jumping and not supported:
            self.is_jumping = True
            self.velocity_y = 0.0
            self.set_state("jump")

        if not self.is_jumping:
            return

        self.velocity_y += 3000.0 * dt
        self.pos_y += self.velocity_y * dt
        self.rect.y = round(self.pos_y)

        if self.velocity_y < 0:
            for obj in solid_objects:
                if obj.passable:
                    continue
                obstacle = obj.rect
                crossed_bottom = (
                    self.rect.right > obstacle.left
                    and self.rect.left < obstacle.right
                    and self.rect.top <= obstacle.bottom <= previous_bottom - self.rect.height
                )
                if crossed_bottom:
                    self.rect.top = obstacle.bottom
                    self.pos_y = float(self.rect.y)
                    self.velocity_y = 0.0
                    break

        if was_falling:
            landing_y = None
            for obj in solid_objects:
                if obj.passable:
                    continue
                surface = obj.rect
                overlaps_x = (
                    self.rect.right > surface.left
                    and self.rect.left < surface.right
                )
                crossed_top = (
                    previous_bottom <= surface.top <= self.rect.bottom
                )
                if overlaps_x and crossed_top:
                    if landing_y is None or surface.top < landing_y:
                        landing_y = surface.top

            if landing_y is None and self.rect.bottom >= map_height:
                landing_y = map_height

            if landing_y is not None:
                self.rect.bottom = landing_y
                self.pos_y = float(self.rect.y)
                self.velocity_y = 0.0
                self.is_jumping = False
                if self.state == "jump":
                    self.set_state("idle")

    def update(self, dt):

        animation_name = (
            f"{self.state}_{self.direction}"
        )

        frames = self.animations[animation_name]

        self.animation_timer += dt

        while self.animation_timer >= self.animation_speed:

            self.animation_timer -= self.animation_speed

            if self.state == "attack":
                self.frame_index += 1
                if self.frame_index >= len(frames):
                    self.frame_index = len(frames) - 1
                    self.attack_finished = True
                    self.set_state("idle")
                    break
            else:
                self.frame_index = (self.frame_index + 1) % len(frames)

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
