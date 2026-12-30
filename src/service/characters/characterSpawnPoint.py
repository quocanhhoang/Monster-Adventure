from src.core.settings import *
from src.service.animations.characterAnimation import Player

def spawn_character():
    for obj in tmx_data.objects:

        if obj.name == "player_spawn":
            spawn_x = obj.x
            spawn_y = obj.y
            break