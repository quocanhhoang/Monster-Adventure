from dataclasses import dataclass, fields


@dataclass
class PlayerInformation:
    attack: int = 10
    armor: int = 0
    physical_resistance: int = 0
    magic_resistance: int = 0
    fire_resistance: int = 0
    ice_resistance: int = 0
    lightning_resistance: int = 0
    absolute_resistance: int = 0
    armor_penetration: int = 0
    magic_penetration: int = 0
    fire_penetration: int = 0
    ice_penetration: int = 0
    lightning_penetration: int = 0
    critical_rate: int = 5
    critical_damage: int = 150
    speed: int = 100
    fire_damage_bonus: int = 0
    ice_damage_bonus: int = 0
    lightning_damage_bonus: int = 0
    dodge_rate: int = 0
    block_rate: int = 0
    block_power: int = 0
    hp_regeneration: int = 0
    mp_regeneration: int = 0

    def rows(self):
        return [(field.name.replace("_", " ").title(), getattr(self, field.name)) for field in fields(self)]

