from dataclasses import dataclass
from enum import Enum
import pygame as pg


class MenuTab(str, Enum):
    INVENTORY = "inventory"
    POTENTIAL = "potential"
    SKILL = "skill"
    INFORMATION = "information"
    EQUIPMENT = "equipment"


@dataclass
class MenuState:
    open: bool = False
    tab: MenuTab = MenuTab.INVENTORY
    selected_index: int | None = None

    def toggle(self):
        self.open = not self.open
        self.selected_index = None

    def close(self):
        self.open = False
        self.selected_index = None

    def select(self, index: int | None):
        self.selected_index = index

    def next_tab(self):
        tabs = list(MenuTab)
        self.tab = tabs[(tabs.index(self.tab) + 1) % len(tabs)]
        self.selected_index = None

    def previous_tab(self):
        tabs = list(MenuTab)
        self.tab = tabs[(tabs.index(self.tab) - 1) % len(tabs)]
        self.selected_index = None


class MenuController:
    def __init__(self, inventory, potentials, skills, information, equipment):
        self.state = MenuState()
        self.inventory = inventory
        self.potentials = potentials
        self.skills = skills
        self.information = information
        self.equipment = equipment

    def handle_event(self, event):
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                self.state.close()
            elif event.key in (pg.K_a, pg.K_LEFT):
                self.state.previous_tab()
            elif event.key in (pg.K_d, pg.K_RIGHT):
                self.state.next_tab()
            elif event.key == pg.K_RETURN:
                self._activate_selection()
        elif event.type == pg.MOUSEBUTTONUP and event.button == 1:
            x, y = event.pos
            if 60 <= y <= 81:
                self.state.tab = list(MenuTab)[max(0, min(4, (x - 60) // 232))]
                self.state.selected_index = None
            elif y > 620 and x > 900:
                self.state.close()
            elif y > 620 and x < 300:
                self._activate_selection()
            else:
                self._select_at(x, y)

    def _select_at(self, x, y):
        if self.state.tab == MenuTab.INVENTORY and 78 <= x < 450 and 105 <= y < 345:
            column, row = (x - 68) // 62, (y - 105) // 48
            self.state.select(row * 6 + column if 0 <= column < 6 else None)
        elif self.state.tab in (MenuTab.POTENTIAL, MenuTab.SKILL):
            self.state.select(max(0, (y - 145) // 42))
        elif self.state.tab == MenuTab.EQUIPMENT:
            column, row = (x - 75) // 150, (y - 105) // 42
            self.state.select(row * 2 + column)

    def _activate_selection(self):
        if self.state.tab == MenuTab.INVENTORY:
            self.inventory.use(self.state.selected_index)
        elif self.state.tab == MenuTab.POTENTIAL:
            self.potentials.upgrade(self.state.selected_index)
        elif self.state.tab == MenuTab.SKILL:
            self.skills.upgrade(self.state.selected_index)
        elif self.state.tab == MenuTab.EQUIPMENT and self.state.selected_index is not None:
            slots = list(self.equipment.slots)
            if 0 <= self.state.selected_index < len(slots):
                self.equipment.unequip(slots[self.state.selected_index])

    def content(self):
        from src.display.menu_ui.inventory_ui import InventoryUI
        from src.display.menu_ui.potential_ui import PotentialUI
        from src.display.menu_ui.skill_ui import SkillUI
        from src.display.menu_ui.information_player_ui import InformationPlayerUI
        from src.display.menu_ui.equipment_ui import EquipmentUI
        contents = {
            MenuTab.INVENTORY: (InventoryUI, {"inventory": self.inventory}),
            MenuTab.POTENTIAL: (PotentialUI, {"manager": self.potentials}),
            MenuTab.SKILL: (SkillUI, {"manager": self.skills}),
            MenuTab.INFORMATION: (InformationPlayerUI, {"info": self.information}),
            MenuTab.EQUIPMENT: (EquipmentUI, {"equipment": self.equipment}),
        }
        content_type, attributes = contents[self.state.tab]
        content = content_type()
        content.__dict__.update(attributes)
        return content

