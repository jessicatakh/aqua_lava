import pygame

pygame.init()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
PINK = (255, 182, 193)
BABY_PINK = (255, 192, 203)

TITLE_FONT = pygame.font.SysFont("Arial", 70, bold=True)
BTN_FONT = pygame.font.SysFont("Arial", 40, bold=True)

def draw_button(screen, text, x, y, w, h):
    pygame.draw.rect(screen, WHITE, (x, y, w, h), border_radius=12)
    pygame.draw.rect(screen, BLACK, (x, y, w, h), 3, border_radius=12)

    label = BTN_FONT.render(text, True, BLACK)
    screen.blit(label, (x + w//2 - label.get_width()//2, y + h//2 - label.get_height()//2))

def draw_win_page():
    screen = pygame.display.get_surface()
    screen.fill(BABY_PINK)

    title = TITLE_FONT.render(" WIN", True, BLACK)
    screen.blit(title, (400 - title.get_width()//2, 80))

    draw_button(screen, "Next Level N", 250, 220, 300, 70)
    draw_button(screen, "Select Level S", 250, 320, 300, 70)
    draw_button(screen, "Restart R", 250, 420, 300, 70)