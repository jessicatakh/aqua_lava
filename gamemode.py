
import pygame
import game_over


from level_manager import draw_level_select
from renderer import draw_game
import win


def game_mode(screen,state,assets,level_manager):
        GAME_MODE = "select_level"   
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

