import pygame as pg


class PotentialUI:
    def draw(self, screen, ui, rect, state):
        manager = self.manager
        ui._text(screen, f"Điểm tiềm năng: {manager.points}", (rect.x + 15, rect.y + 12))
        for index, item in enumerate(manager.items):
            y = rect.y + 50 + index * 42
            ui._text(screen, f"{item.name}  Lv.{item.level}", (rect.x + 20, y))
            ui._text(screen, item.description, (rect.x + 190, y))

