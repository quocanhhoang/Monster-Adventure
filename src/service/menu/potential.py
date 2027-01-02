from dataclasses import dataclass


@dataclass
class Potential:
    name: str
    description: str
    level: int = 0
    cost: int = 1


class PotentialManager:
    def __init__(self):
        self.points = 0
        self.items = [
            Potential("Sức mạnh", "Tăng sát thương vật lý."),
            Potential("Thân pháp", "Tăng tốc độ di chuyển."),
            Potential("Sinh lực", "Tăng HP tối đa."),
            Potential("Thể lực", "Tăng MP tối đa."),
        ]

    def upgrade(self, index: int | None) -> bool:
        if index is None or not 0 <= index < len(self.items) or self.points < self.items[index].cost:
            return False
        self.points -= self.items[index].cost
        self.items[index].level += 1
        return True

