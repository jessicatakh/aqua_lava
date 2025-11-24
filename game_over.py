
import pygame

pygame.init()
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (230, 70, 70)
DARK_RED = (180, 40, 40)
TITLE_FONT = pygame.font.SysFont("Arial", 70, bold=True)
BTN_FONT = pygame.font.SysFont("Arial", 40, bold=True)




def draw_button(screen, text, x, y, w, h):
    pygame.draw.rect(screen, WHITE, (x, y, w, h), border_radius=12)
    pygame.draw.rect(screen, BLACK, (x, y, w, h), 3, border_radius=12)

    label = BTN_FONT.render(text, True, BLACK)
    screen.blit(label, (x + w//2 - label.get_width()//2,y + h//2 - label.get_height()//2))



def draw_lose_page():
    screen = pygame.display.get_surface()
    screen.fill(RED)
    
    title = TITLE_FONT.render("lose", True, BLACK)
    # screen.blit(title, (400 - title.get_width()//4, 110))
    # screen.blit(title, (400 -TITLE_FONT.render("lose", True, BLACK).get_width()//2, 80))
    
    
    screen.blit(title, (400 - title.get_width()//2, 80))
    
    draw_button(screen, "Select Level S", 250, 320, 300, 70)
    draw_button(screen, "Try Again R", 250, 420, 300, 70)
