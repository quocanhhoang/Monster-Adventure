from functools import lru_cache
from pathlib import Path

import pygame as pg

import src.core.settings as settings
from src.service.animations.characterAnimation import Player

PANEL_POSITION = (16, 16)
PANEL_SIZE = (168, 60)
PORTRAIT_POSITION = (14, 16)
PORTRAIT_SIZE = 28
BAR_POSITION_X = 50
BAR_WIDTH = 104
BAR_HEIGHT = 3
ROW_Y = (15, 33, 51)
BAR_TRACK_COLOR = (38, 29, 27)
TEXT_COLOR = (255, 237, 200)


@lru_cache(maxsize=1)
def _load_assets(
    asset_dir: Path,
) -> tuple[pg.Surface, pg.Surface, pg.Surface, pg.Surface]:
    panel = pg.transform.scale(
        pg.image.load(str(asset_dir / "player_panel.png")).convert_alpha(),
        PANEL_SIZE,
    )
    hp_bar = pg.image.load(str(asset_dir / "hp_bar.png")).convert_alpha()
    mp_bar = pg.image.load(str(asset_dir / "mp_bar.png")).convert_alpha()
    exp_bar = pg.image.load(str(asset_dir / "exp_bar.png")).convert_alpha()
    return panel, hp_bar, mp_bar, exp_bar


@lru_cache(maxsize=1)
def _font() -> pg.font.Font:
    if not pg.font.get_init():
        pg.font.init()
    return pg.font.Font(None, 12)


def _bar_ratio(value: int, maximum: int) -> float:
    if maximum <= 0:
        return 0.0
    return max(0.0, min(1.0, value / maximum))


def draw_player_panel(screen: pg.Surface, player: Player) -> None:
    panel, hp_bar, mp_bar, exp_bar = _load_assets(settings.PLAYER_PANEL_DIR)
    screen.blit(panel, PANEL_POSITION)

    portrait = pg.transform.scale(
        player.image,
        (PORTRAIT_SIZE, PORTRAIT_SIZE),
    )
    mask = pg.Surface((PORTRAIT_SIZE, PORTRAIT_SIZE), pg.SRCALPHA)
    pg.draw.circle(
        mask,
        (255, 255, 255, 255),
        (PORTRAIT_SIZE // 2, PORTRAIT_SIZE // 2),
        PORTRAIT_SIZE // 2 - 1,
    )
    portrait.blit(mask, (0, 0), special_flags=pg.BLEND_RGBA_MULT)
    screen.blit(
        portrait,
        (
            PANEL_POSITION[0] + PORTRAIT_POSITION[0],
            PANEL_POSITION[1] + PORTRAIT_POSITION[1],
        ),
    )

    rows = (
        ("HP", player.hp, player.max_hp, hp_bar),
        ("MP", player.mp, player.max_mp, mp_bar),
        ("EXP", player.exp, player.exp_to_next, exp_bar),
    )
    font = _font()
    for index, (label, value, maximum, texture) in enumerate(rows):
        bar_y = PANEL_POSITION[1] + ROW_Y[index]
        bar_rect = pg.Rect(
            PANEL_POSITION[0] + BAR_POSITION_X,
            bar_y,
            BAR_WIDTH,
            BAR_HEIGHT,
        )
        pg.draw.rect(screen, BAR_TRACK_COLOR, bar_rect)

        fill_width = round(BAR_WIDTH * _bar_ratio(value, maximum))
        if fill_width:
            scaled_bar = pg.transform.scale(
                texture,
                (fill_width, BAR_HEIGHT),
            )
            screen.blit(scaled_bar, bar_rect.topleft)

        value_text = f"{label} {value}/{maximum}"
        value_surface = font.render(value_text, True, TEXT_COLOR)
        value_rect = value_surface.get_rect(center=bar_rect.center)
        shadow = font.render(value_text, True, (20, 15, 15))
        screen.blit(shadow, shadow.get_rect(center=(bar_rect.centerx + 1, bar_rect.centery + 1)))
        screen.blit(value_surface, value_rect)
