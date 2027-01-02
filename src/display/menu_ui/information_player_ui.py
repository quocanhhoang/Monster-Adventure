class InformationPlayerUI:
    def draw(self, screen, ui, rect, state):
        for index, (name, value) in enumerate(self.info.rows()):
            x = rect.x + 20 + (index % 2) * 240
            y = rect.y + 15 + (index // 2) * 30
            ui._text(screen, f"{name}: {value}", (x, y))

