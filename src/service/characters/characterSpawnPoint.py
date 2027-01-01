from src.service.animations.characterAnimation import Player


def place_player_at_spawn(
    player: Player,
    position: tuple[float, float],
) -> None:
    player.rect.midbottom = position
    player.pos_x = float(player.rect.x)
    player.pos_y = float(player.rect.y)
    player.ground_y = float(player.rect.bottom)
    player.velocity_y = 0.0
    player.is_jumping = False
    if player.state == "jump":
        player.set_state("idle")