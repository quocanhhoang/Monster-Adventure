class SkillUI:
    def draw(self, screen, ui, rect, state):
        manager = self.manager
        ui._text(screen, f"Điểm kĩ năng: {manager.points}", (rect.x + 15, rect.y + 12))
        for index, skill in enumerate(manager.skills):
            x = rect.x + 20 + index * 150
            ui._text(screen, skill.name, (x, rect.y + 65))
            ui._text(screen, f"Lv.{skill.level}", (x, rect.y + 90))
        ui._text(screen, "Chọn kĩ năng để xem mô tả và tăng cấp", (rect.x + 15, rect.bottom - 35))

