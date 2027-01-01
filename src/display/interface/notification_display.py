from functools import lru_cache

import pygame as pg

from src.service.notifications.notification_manager import NotificationState


@lru_cache(maxsize=1)
def _font() -> pg.font.Font:
    if not pg.font.get_init():
        pg.font.init()
    return pg.font.Font(None, 32)


def draw_notification(
    screen: pg.Surface,
    state: NotificationState,
) -> None:
    alpha = max(0, min(255, state.alpha))
    if alpha == 0:
        return

    font = _font()
    text = font.render(state.message, True, (255, 255, 255))
    padding = 14
    panel = pg.Surface(
        (text.get_width() + padding * 2, text.get_height() + padding * 2),
        pg.SRCALPHA,
    )
    panel.fill((20, 20, 20, round(210 * alpha / 255)))
    text.set_alpha(alpha)
    panel.blit(text, (padding, padding))

    screen.blit(
        panel,
        ((screen.get_width() - panel.get_width()) // 2, 28),
    )
