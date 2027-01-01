from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

import pygame as pg
import pytmx
from pytmx.util_pygame import load_pygame

if TYPE_CHECKING:
    from src.service.animations.characterAnimation import Player


class MapConfigurationError(ValueError):
    """Raised when a map or transition object is incomplete or inconsistent."""


@dataclass(frozen=True)
class SolidObject:
    rect: pg.Rect
    passable: bool


@dataclass(frozen=True)
class MapTransition:
    name: str
    rect: pg.Rect
    destination_map: str
    destination_spawn: str
    locked: bool = False
    locked_message: str = "Map này chưa mở"


@dataclass(frozen=True)
class MapScene:
    map_id: str
    tmx_data: pytmx.TiledMap
    width: int
    height: int
    solid_objects: tuple[SolidObject, ...]
    spawn_points: dict[str, tuple[float, float]]
    transitions: tuple[MapTransition, ...]


class MapManager:
    def __init__(self, map_directory: Path):
        self.map_directory = Path(map_directory).resolve()
        self._wait_for_transition_exit = False

    def _map_path(self, map_id: str) -> Path:
        if (
            not isinstance(map_id, str)
            or not map_id
            or Path(map_id).name != map_id
            or Path(map_id).suffix
        ):
            raise ValueError(f"Invalid map id: {map_id!r}")

        path = (self.map_directory / f"{map_id}.tmx").resolve()
        if path.parent != self.map_directory:
            raise ValueError(f"Map id escapes map directory: {map_id!r}")
        if not path.is_file():
            raise FileNotFoundError(f"Map file not found: {path}")
        return path

    def load(self, map_id: str) -> MapScene:
        path = self._map_path(map_id)
        tmx_data = load_pygame(str(path))
        width = tmx_data.width * tmx_data.tilewidth
        height = tmx_data.height * tmx_data.tileheight
        if width <= 0 or height <= 0:
            raise MapConfigurationError(f"Map {map_id!r} has invalid dimensions")

        solid_objects = []
        spawn_points = {}
        transitions = []
        for obj in tmx_data.objects:
            if obj.type == "Solid" and obj.width > 0 and obj.height > 0:
                solid_objects.append(
                    SolidObject(
                        pg.Rect(
                            round(obj.x),
                            round(obj.y),
                            round(obj.width),
                            round(obj.height),
                        ),
                        bool(obj.properties.get("passable", False)),
                    )
                )
            elif obj.type == "PlayerSpawn":
                if not obj.name:
                    raise MapConfigurationError(
                        f"Map {map_id!r} has an unnamed player spawn"
                    )
                if obj.name in spawn_points:
                    raise MapConfigurationError(
                        f"Map {map_id!r} has duplicate spawn {obj.name!r}"
                    )
                spawn_points[obj.name] = (float(obj.x), float(obj.y))
            elif obj.type == "MapTransition":
                properties = obj.properties
                destination_map = properties.get("destination_map")
                destination_spawn = properties.get("destination_spawn")
                if not obj.name or obj.width <= 0 or obj.height <= 0:
                    raise MapConfigurationError(
                        f"Map {map_id!r} has an invalid transition object"
                    )
                if not isinstance(destination_map, str) or not destination_map:
                    raise MapConfigurationError(
                        f"Transition {obj.name!r} in {map_id!r} needs destination_map"
                    )
                if not isinstance(destination_spawn, str) or not destination_spawn:
                    raise MapConfigurationError(
                        f"Transition {obj.name!r} in {map_id!r} needs destination_spawn"
                    )
                self._validate_map_id(destination_map)
                locked = properties.get("locked", False)
                locked_message = properties.get("locked_message", "Map này chưa mở")
                if not isinstance(locked, bool):
                    raise MapConfigurationError(
                        f"Transition {obj.name!r} in {map_id!r} has a non-boolean locked value"
                    )
                if not isinstance(locked_message, str) or not locked_message:
                    raise MapConfigurationError(
                        f"Transition {obj.name!r} in {map_id!r} has an invalid locked_message"
                    )
                transitions.append(
                    MapTransition(
                        name=obj.name,
                        rect=pg.Rect(
                            round(obj.x),
                            round(obj.y),
                            round(obj.width),
                            round(obj.height),
                        ),
                        destination_map=destination_map,
                        destination_spawn=destination_spawn,
                        locked=locked,
                        locked_message=locked_message,
                    )
                )

        if "player_spawn" not in spawn_points:
            raise MapConfigurationError(
                f"Map {map_id!r} is missing the player_spawn point"
            )

        return MapScene(
            map_id=map_id,
            tmx_data=tmx_data,
            width=width,
            height=height,
            solid_objects=tuple(solid_objects),
            spawn_points=spawn_points,
            transitions=tuple(transitions),
        )

    def transition(self, scene: MapScene, zone: MapTransition) -> MapScene:
        if zone not in scene.transitions:
            raise MapConfigurationError(
                f"Transition {zone.name!r} does not belong to map {scene.map_id!r}"
            )
        if zone.locked:
            raise MapConfigurationError(
                f"Transition {zone.name!r} is locked"
            )

        destination = self.load(zone.destination_map)
        if zone.destination_spawn not in destination.spawn_points:
            raise MapConfigurationError(
                f"Map {zone.destination_map!r} is missing spawn "
                f"{zone.destination_spawn!r}"
            )
        return destination

    def handle_contact(
        self,
        scene: MapScene,
        player: "Player",
        previous_rect: pg.Rect,
    ) -> tuple[MapScene, str | None]:
        from src.service.characters.characterSpawnPoint import (
            place_player_at_spawn,
        )
        from src.service.characters.transition_collision import (
            eject_from_transition,
            find_transition_collision,
        )

        zone = find_transition_collision(player.rect, scene.transitions)
        if self._wait_for_transition_exit:
            if zone is not None:
                return scene, None
            self._wait_for_transition_exit = False

        if zone is None:
            return scene, None
        if zone.locked:
            eject_from_transition(player, zone, previous_rect)
            return scene, zone.locked_message

        destination = self.transition(scene, zone)
        place_player_at_spawn(
            player,
            destination.spawn_points[zone.destination_spawn],
        )
        self._wait_for_transition_exit = True
        return destination, None

    @staticmethod
    def _validate_map_id(map_id: str) -> None:
        if (
            not map_id
            or Path(map_id).name != map_id
            or Path(map_id).suffix
        ):
            raise MapConfigurationError(f"Invalid destination map id: {map_id!r}")