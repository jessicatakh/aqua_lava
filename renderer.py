import pygame
from game_state import GameState

BABY_PINK = (255, 182, 193)
LIGHT_PINK = (255, 192, 203)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
GRAY = (100, 100, 100)
BLUE = (0, 120, 255)


def draw_game(screen, state: GameState, assets: dict) -> None:


    player = assets["player"]
    house = assets["house"]
    ice_img = assets["ice"]
    timer_font = assets["timer_font"]
    screen.fill(LIGHT_PINK)
    for bx in range(16):
        for by in range(11):
            pygame.draw.rect(screen, WHITE, pygame.Rect(bx * 50, by * 50, 50, 50), 1)
    for group in state.block_position:
        for (x, y) in group:
            pygame.draw.rect(screen, BABY_PINK, pygame.Rect(x * 50, y * 50, 50, 50))
            pygame.draw.rect(screen, GRAY, pygame.Rect(x * 50, y * 50, 50, 50), 1)
    for (lx, ly) in state.lava_position:
        pygame.draw.rect(screen, RED, pygame.Rect(lx * 50, ly * 50, 50, 50))
    for (ax, ay) in state.aqua_position:
        pygame.draw.rect(screen, BLUE, pygame.Rect(ax * 50, ay * 50, 50, 50))
    for (ix, iy) in state.ice_position:
        screen.blit(ice_img, (ix * 50, iy * 50))
    for idx, (tix, tiy) in enumerate(state.timer_position):
        pygame.draw.rect(screen, GREEN, pygame.Rect(tix * 50, tiy * 50, 50, 50))
        t_value = state.timer[idx] if idx < len(state.timer) else 0
        text_surface = timer_font.render(str(t_value), True, WHITE)
        screen.blit(text_surface, (tix * 50 + 10, tiy * 50 + 5))
    for (bx, by) in state.background:
        pygame.draw.rect(screen, WHITE, pygame.Rect(bx * 50, by * 50, 50, 50))
    for (tx, ty) in state.blocks_transform_position:
        pygame.draw.rect(screen, GRAY, pygame.Rect(tx * 50, ty * 50, 50, 50))
    for (kx, ky) in state.keys:
        pygame.draw.rect(screen, (255, 255, 0), (kx*50, ky*50, 50, 50)) 
    for (dx, dy) in state.doors:
       color = (100, 50, 0) if not state.doors_open else (150, 120, 80)
       pygame.draw.rect(screen, color, (dx*50, dy*50, 50, 50))
    player_rect = player.get_rect()
    player_rect.topleft = (state.player_grid_x * 50, state.player_grid_y * 50)
    screen.blit(player, player_rect)
    screen.blit(house, (state.house_x * 50, state.house_y * 50))
