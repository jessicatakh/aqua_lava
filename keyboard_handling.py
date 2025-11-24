import sys
import pygame

from mechanics import update_game_logic



def k_handling(level_manager):
        global game 
        game="select_level";
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if game== "select_level":
                if  event.type == pygame.MOUSEBUTTONDOWN :
                    selected = level_manager.get_selected_level(pygame.mouse.get_pos(), level_manager)
                    if selected is not None:
                        state = level_manager.load_level(selected)
                        game = "playing"
            if game == "select_level":
                if  event.type == pygame.KEYDOWN :
                    if  event.key == pygame.K_KP_ENTER :
                    
                        # selected = get_selected_level(pygame.mouse.get_pos(), level_manager)
                        # if selected is not None:
                            state = 0
                            game = "playing"

            elif game == "playing":
                if event.type == pygame.KEYDOWN:
                    dx = dy = 0
                    
                    
                    
                    
                    if event.key == pygame.K_UP: dy = -1
                    if event.key == pygame.K_DOWN: dy = 1
                    if event.key == pygame.K_LEFT: dx = -1
                    if event.key == pygame.K_RIGHT: dx = 1

                    update_game_logic(state, dx, dy)

            elif game == "win":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_n:  
                        next_level = level_manager.load_next_level()
                        if next_level is None:
                            game = "select_level"
                            
                        else:
                            state = next_level
                            game = "playing"
                            
                            
                            
                    if event.key == pygame.K_r: 
                        state = level_manager.load_level(level_manager.current_level)
                        game = "playing"
                    elif event.key == pygame.K_s:  
                        game = "select_level"

            elif game == "lose":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        state = level_manager.load_level(level_manager.current_level)
                        game = "playing"

                    elif event.key == pygame.K_s:
                        game = "select_level"
