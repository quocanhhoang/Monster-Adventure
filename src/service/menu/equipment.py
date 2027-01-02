from dataclasses import dataclass


SLOTS = ("Vũ khí", "Áo", "Quần", "Găng", "Giày", "Nón", "Nhẫn", "Ngọc bội", "Bùa", "Bông tai")


@dataclass
class Equipment:
    slots: dict[str, object | None]

    @classmethod
    def empty(cls):
        return cls({name: None for name in SLOTS})

    def unequip(self, slot: str):
        item = self.slots.get(slot)
        self.slots[slot] = None
        return item

