from typing import Sequence

import pygame as pg

from src.service.animations.characterAnimation import Player
from src.service.map.map_handle import MapTransition


def find_transition_collision(
    player_rect: pg.Rect,
    transitions: Sequence[MapTransition],
) -> MapTransition | None:
    return next(
        (zone for zone in transitions if player_rect.colliderect(zone.rect)),
        None,
    )


def eject_from_transition(
    player: Player,
    zone: MapTransition,
    previous_rect: pg.Rect,
    gap: int = 12,
) -> None:
    if gap < 0:
        raise ValueError("Ejection gap cannot be negative")

    rect = player.rect
    area = zone.rect
    if previous_rect.right <= area.left:
        rect.right = area.left - gap
    elif previous_rect.left >= area.right:
        rect.left = area.right + gap
    elif previous_rect.bottom <= area.top:
        rect.bottom = area.top - gap
    elif previous_rect.top >= area.bottom:
        rect.top = area.bottom + gap
    else:
        candidates = (
            ("right", area.left - gap),
            ("left", area.right + gap),
            ("bottom", area.top - gap),
            ("top", area.bottom + gap),
        )
        edge, value = min(
            candidates,
            key=lambda candidate: abs(
                getattr(rect, candidate[0]) - candidate[1]
            ),
        )
        setattr(rect, edge, value)

    player.pos_x = float(rect.x)
    player.pos_y = float(rect.y)
    player.ground_y = float(rect.bottom)
    player.velocity_y = 0.0
    player.is_jumping = False
    if player.state == "jump":
        player.set_state("idle")
