from dataclasses import dataclass


@dataclass
class Skill:
    name: str
    description: str
    level: int = 1
    cost: int = 1


class SkillManager:
    def __init__(self):
        self.points = 0
        self.skills = [
            Skill("Đòn đánh", "Đòn tấn công cơ bản."),
            Skill("Nhảy", "Nhảy qua chướng ngại vật."),
        ]

    def upgrade(self, index: int | None) -> bool:
        if index is None or not 0 <= index < len(self.skills) or self.points < self.skills[index].cost:
            return False
        self.points -= self.skills[index].cost
        self.skills[index].level += 1
        return True

