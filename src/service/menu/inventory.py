from dataclasses import dataclass


@dataclass
class InventoryItem:
    name: str
    description: str
    quantity: int = 1


class Inventory:
    SLOT_COUNT = 30

    def __init__(self):
        self.slots: list[InventoryItem | None] = [None] * self.SLOT_COUNT

    def add(self, item: InventoryItem) -> bool:
        for index, slot in enumerate(self.slots):
            if slot and slot.name == item.name:
                slot.quantity += item.quantity
                return True
            if slot is None:
                self.slots[index] = item
                return True
        return False

    def selected(self, index: int | None):
        return self.slots[index] if index is not None and 0 <= index < self.SLOT_COUNT else None

    def use(self, index: int | None) -> InventoryItem | None:
        item = self.selected(index)
        if item is None:
            return None
        item.quantity -= 1
        if item.quantity <= 0:
            self.slots[index] = None
        return item

