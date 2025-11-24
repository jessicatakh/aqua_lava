import pygame

from aqua_lava_level_1 import make_level1
from aqua_lava_level_2 import make_level2
from aqua_lava_level_3 import make_level3
from aqua_lava_level_4 import make_level4
from aqua_lava_level_5 import make_level5
from aqua_lava_level_15 import make_level15
from aqua_lava_level_6 import make_level6
from aqua_lava_level_7 import make_level7



class LevelManager:
    def __init__(self):
        self.levels = [
                    make_level1,
            make_level2,
            make_level3,
            make_level4,
            
            
            make_level5,
            make_level6,
            make_level7,

            make_level15,
            
        ]
        self.current_level = 0
        self.unlocked_levels = 1
        self.cursor = 0
    def load_level(self, index):
        self.current_level = index
        self.cursor = index
        return self.levels[index]()
    def load_next_level(self):
        if self.current_level + 1 < len(self.levels):
            self.current_level += 1
            if self.unlocked_levels < self.current_level + 1:
                self.unlocked_levels = self.current_level + 1
            self.cursor = self.current_level
            return self.levels[self.current_level]()

        return None

    def get_unlocked_levels(self):
        return self.unlocked_levels


    def get_level_count(self):
        return len(self.levels)


pygame.init()
FONT = pygame.font.SysFont("Arial", 36, bold=True)
WHITE = (255,255,255)
BLACK = (0,0,0)
PINK = (255,192,203)
GRAY = (120,120,120)


def draw_level_select(screen, level_manager):
    screen.fill(PINK)

    title = FONT.render("Select Level", True, BLACK)
    screen.blit(title, (300, 50))

    unlocked = level_manager.get_unlocked_levels()
    total = level_manager.get_level_count()
    cursor = level_manager.cursor
    y = 150
    for i in range(total):
        text = f"Level {i+1}"

# cursort<unlocked:

        if i == cursor:
            pygame.draw.rect(screen, (255,230,240), (330, y-10, 230, 60), border_radius=8)

        if i < unlocked:
            color = BLACK
        else:
            color = GRAY

        label = FONT.render(text, True, color)
        screen.blit(label, (350, y))

        y += 60


def get_selected_level(mouse_pos, level_manager):
    x, y = mouse_pos
    if 300 < x < 500:
        
        
        index = (y - 150) // 60
        if 0 <= index < level_manager.get_level_count():
            
            
            
            if index < level_manager.get_unlocked_levels():
                level_manager.cursor = index
                return index
    return None
