import pygame as pg


class InventoryUI:
    def draw(self, screen, ui, rect, state):
        inventory = self.inventory
        for index in range(inventory.SLOT_COUNT):
            x = rect.x + (index % 6) * 62 + 8
            y = rect.y + (index // 6) * 48 + 8
            slot = pg.Rect(x, y, 52, 38)
            pg.draw.rect(screen, (70, 58, 55), slot, 2)
            item = inventory.slots[index]
            if item:
                ui._text(screen, item.name[:7], slot.center, center=True)
                ui._text(screen, item.quantity, (slot.right - 4, slot.bottom - 4), center=True)

