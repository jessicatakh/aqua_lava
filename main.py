
import sys
import pygame

from aqua_lava_level_1 import make_level1
import game_over
import win

from level_manager import LevelManager ,draw_level_select, get_selected_level





from renderer import draw_game
from mechanics import update_game_logic


def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 550))
    pygame.display.set_caption("Aqua & Lava")
    clock = pygame.time.Clock()


    player = pygame.image.load("images/jessica.jpg")
    house = pygame.image.load("images/house.gif")
    ice_img = pygame.image.load("images/duck.gif")

    player = pygame.transform.scale(player, (50, 50))
    house = pygame.transform.scale(house, (50, 50))
    ice_img = pygame.transform.scale(ice_img, (50, 50))

    timer_font = pygame.font.Font(None, 45)

    assets = {
        "player": player,
        "house": house,
        "ice": ice_img,
        "timer_font": timer_font,
    }

    level_manager = LevelManager()




    GAME_MODE = "select_level"   

    state = None  

    running = True
    while running:

        if GAME_MODE == "select_level":
            draw_level_select(screen, level_manager)

        elif GAME_MODE == "playing":
            draw_game(screen, state, assets)

            if (state.player_grid_x, state.player_grid_y) == (state.house_x, state.house_y):
                GAME_MODE = "win"

            elif (state.player_grid_x, state.player_grid_y) in state.lava_position:
                GAME_MODE = "lose"



        elif GAME_MODE == "win":
            win.draw_win_page()

        elif GAME_MODE == "lose":
            game_over.draw_lose_page()

        pygame.display.update()
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if GAME_MODE == "select_level":
                if  event.type == pygame.MOUSEBUTTONDOWN :
                    selected = get_selected_level(pygame.mouse.get_pos(), level_manager)
                    if selected is not None:
                        state = level_manager.load_level(selected)
                        GAME_MODE = "playing"
            if GAME_MODE == "select_level":
                if  event.type == pygame.KEYDOWN :
                    if  event.key == pygame.K_KP_ENTER :
                    
                        # selected = get_selected_level(pygame.mouse.get_pos(), level_manager)
                        # if selected is not None:
                            state = 0
                            GAME_MODE = "playing"

            elif GAME_MODE == "playing":
                if event.type == pygame.KEYDOWN:
                    dx = dy = 0
                    
                    
                    
                    
                    if event.key == pygame.K_UP: dy = -1
                    if event.key == pygame.K_DOWN: dy = 1
                    if event.key == pygame.K_LEFT: dx = -1
                    if event.key == pygame.K_RIGHT: dx = 1

                    update_game_logic(state, dx, dy)

            elif GAME_MODE == "win":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_n:  
                        next_level = level_manager.load_next_level()
                        if next_level is None:
                            GAME_MODE = "select_level"
                            
                        else:
                            state = next_level
                            GAME_MODE = "playing"
                            
                            
                            
                    if event.key == pygame.K_r: 
                        state = level_manager.load_level(level_manager.current_level)
                        GAME_MODE = "playing"
                    elif event.key == pygame.K_s:  
                        GAME_MODE = "select_level"

            elif GAME_MODE == "lose":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        state = level_manager.load_level(level_manager.current_level)
                        GAME_MODE = "playing"

                    elif event.key == pygame.K_s:
                        GAME_MODE = "select_level"


if __name__ == "__main__":
    main()
