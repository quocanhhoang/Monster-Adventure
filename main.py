import pygame as pg
import src.core.settings as settings

from src.service.animations.characterAnimation import Player
from src.service.camera.camera_following import camera_following_character
from src.service.characters.transition_collision import find_transition_collision
from src.service.keyboard.keyboard import key_movement
from src.service.map.map_handle import MapManager
from src.service.movement.movement import move
from src.service.notifications.notification_manager import NotificationManager
from src.display.interface.notification_display import draw_notification
from src.display.interface.player_panel_display import draw_player_panel
from src.display.map.map_renderer import draw_map, draw_transition_zones
from src.service.menu.menu import MenuController
from src.service.menu.inventory import Inventory
from src.service.menu.potential import PotentialManager
from src.service.menu.skill import SkillManager
from src.service.menu.information_player import PlayerInformation
from src.service.menu.equipment import Equipment
from src.display.menu_ui.menu_ui import MenuUI


def main(run=True):
    map_manager = MapManager(settings.MAP_DIRECTORY)
    scene = map_manager.load("village")
    player = Player(
        *scene.spawn_points["player_spawn"],
        settings.FIGHTER_DIR,
    )
    if hasattr(player, "load_stats"):
        player.load_stats(settings.PLAYER_SAVE_FILE)
    notifications = NotificationManager()
    menu = MenuController(Inventory(), PotentialManager(), SkillManager(), PlayerInformation(), Equipment.empty())
    menu_ui = MenuUI()
    running = run

    while running:
        dt = settings.Clock.tick(settings.FPS) / 1000.0
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_m:
                    menu.state.toggle()
                    continue
                if menu.state.open:
                    menu.handle_event(event)
                    continue
                if event.key == pg.K_SPACE:
                    player.start_attack()
                elif event.key in (pg.K_w, pg.K_UP):
                    player.jump()

        if not menu.state.open:
            key_movement(player)
        previous_rect = move(
            player,
            dt,
            scene.width,
            scene.height,
            scene.solid_objects,
        )
        active_zone = find_transition_collision(player.rect, scene.transitions)
        player.update(dt)

        camera_x, camera_y = camera_following_character(
            player,
            settings.SCREEN_WIDTH,
            settings.SCREEN_HEIGHT,
            scene.width,
            scene.height,
            settings.ZOOM,
        )
        settings.SCREEN.fill((0, 0, 0))
        draw_map(
            settings.SCREEN,
            scene.tmx_data,
            camera_x,
            camera_y,
            settings.ZOOM,
        )
        draw_transition_zones(
            settings.SCREEN,
            scene.transitions,
            camera_x,
            camera_y,
            settings.ZOOM,
            active_zone,
        )
        player.draw(
            settings.SCREEN,
            camera_x,
            camera_y,
            settings.ZOOM,
        )
        draw_player_panel(settings.SCREEN, player)
        menu_ui.draw(settings.SCREEN, menu.state, menu.content())
        scene, message = map_manager.handle_contact(
            scene,
            player,
            previous_rect,
        )
        if message is not None:
            notifications.notify(message)
        notification_state = notifications.update(dt)
        if notification_state is not None:
            draw_notification(settings.SCREEN, notification_state)
        pg.display.flip()

    if hasattr(player, "save_stats"):
        player.save_stats(settings.PLAYER_SAVE_FILE)


if __name__ == "__main__":
    main()
