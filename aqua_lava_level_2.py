
from game_state import GameState


def make_level2() -> GameState:

    block_position = [
        [(n, 1) for n in range(1, 4)],
        [(n,1 ) for n in range(5, 15)],
                [(n, 2) for n in range(1, 4)],
        [(n,2 ) for n in range(6, 15)],
        
        
        [(n, 3) for n in range(1, 12)],
        [(n, 4) for n in range(1, 4)],
        [(n, 4) for n in range(6, 15)],
        
        [(n, 5) for n in range(1, 4)],
        [(n, 5) for n in range(5, 12)],
        [(14,5)],
        
        [(n, 6) for n in range(1, 4)],
        [(n, 7) for n in range(1, 4)],
        [(n, 8) for n in range(1, 4)],
        [(n, 9) for n in range(1, 4)],
        
        [(14,6),(14,7),(14,8),(14,9)],
        [(n, 6) for n in range(5, 13)],
        [(n, 7) for n in range(5, 13)],
        [(n, 8) for n in range(5, 13)],
        [(n, 9) for n in range(5, 13)],
    ]

    lava_position = [(1, 1),(1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7),(1, 8),(1, 9),    (14, 9)]
    ice_position = []  
    ice_blocks = set(ice_position)
    blocks_transform_position = [(10,4),(6,6)]  
    aqua_position = [] 
    timer_position = [] 
    timer = []         

    valid_blocks = {pos for group in block_position for pos in group}

    house_x, house_y = 13, 1
    player_grid_x, player_grid_y = 6, 8

    return GameState(
        block_position=block_position,
        ice_position=ice_position,
        lava_position=lava_position,
        valid_blocks=valid_blocks,
        ice_blocks=ice_blocks,
        blocks_transform_position=blocks_transform_position,
        aqua_position=aqua_position,
        timer_position=timer_position,
        timer=timer,
        background=[],
        house_x=house_x,
        house_y=house_y,
        player_grid_x=player_grid_x,
        player_grid_y=player_grid_y,
        state="play",
    )
