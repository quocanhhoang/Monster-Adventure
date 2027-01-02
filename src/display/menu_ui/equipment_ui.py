import pygame as pg


class EquipmentUI:
    def draw(self, screen, ui, rect, state):
        slots = list(self.equipment.slots)
        for index, name in enumerate(slots):
            x = rect.x + 15 + (index % 2) * 150
            y = rect.y + 15 + (index // 2) * 42
            slot = pg.Rect(x, y, 130, 32)
            pg.draw.rect(screen, (70, 58, 55), slot, 1)
            ui._text(screen, name, (x + 8, y + 8))
            if self.equipment.slots[name]:
                ui._text(screen, "Đã mặc", (x + 75, y + 8))
