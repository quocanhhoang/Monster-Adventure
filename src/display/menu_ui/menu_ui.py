import pygame as pg

from src.service.menu.menu import MenuState, MenuTab

BG = (24, 20, 28)
PANEL = (45, 37, 43)
TEXT = (245, 226, 184)
ACCENT = (191, 121, 58)


class MenuUI:
    def __init__(self):
        self.font = None

    def _font(self):
        if self.font is None:
            self.font = pg.font.Font(None, 20)
        return self.font

    def draw(self, screen, state: MenuState, content):
        if not state.open:
            return
        width, height = screen.get_size()
        overlay = pg.Surface((width, height), pg.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        screen.blit(overlay, (0, 0))
        rect = pg.Rect(60, 45, width - 120, height - 90)
        pg.draw.rect(screen, BG, rect)
        pg.draw.rect(screen, ACCENT, rect, 2)
        tabs = ["Hành trang", "Tiềm năng", "Kĩ năng", "Thông tin", "Trang bị"]
        font = self._font()
        tab_width = rect.width // len(tabs)
        for index, label in enumerate(tabs):
            tab_rect = pg.Rect(rect.x + index * tab_width, rect.y, tab_width, 36)
            if list(MenuTab)[index] == state.tab:
                pg.draw.rect(screen, ACCENT, tab_rect)
            self._text(screen, label, tab_rect.center, center=True)
        content_rect = pg.Rect(rect.x + 18, rect.y + 52, rect.width - 36, rect.height - 105)
        pg.draw.rect(screen, PANEL, content_rect)
        content.draw(screen, self, content_rect, state)
        pg.draw.rect(screen, ACCENT, (rect.x + 18, rect.bottom - 45, 130, 28), 1)
        pg.draw.rect(screen, ACCENT, (rect.right - 148, rect.bottom - 45, 130, 28), 1)
        action = {MenuTab.INVENTORY: "Sử dụng", MenuTab.POTENTIAL: "Tăng", MenuTab.SKILL: "Tăng", MenuTab.EQUIPMENT: "Tháo"}.get(state.tab)
        if action:
            self._text(screen, action, (rect.x + 83, rect.bottom - 31), center=True)
        self._text(screen, "Đóng", (rect.right - 83, rect.bottom - 31), center=True)
        self._text(screen, "A/D: chuyển mục    Enter: chọn    Esc: đóng", (rect.centerx, rect.bottom - 25), center=True)

    def _text(self, screen, value, position, center=False):
        rendered = self._font().render(str(value), True, TEXT)
        target = rendered.get_rect(center=position) if center else rendered.get_rect(topleft=position)
        screen.blit(rendered, target)

