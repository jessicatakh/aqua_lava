
from game_state import GameState


def make_level3() -> GameState:

    block_position = [
        [(n, 1) for n in range(1,13)],
        # [(n,2 ) for n in range(1, 12)],

        
        [(1,2),(3,2)],
        [(n, 2) for n in range(11, 15)],
        [(n, 3) for n in range(11, 15)],
        [(n, 4) for n in range(11, 15)],
        [(n, 5) for n in range(11, 15)],
        [(1,3),(1,4),(1,5),(1,6),(1,7),(1,8)],
        [(n, 3) for n in range(3, 5)],
        [(n, 4) for n in range(3, 5)],
        [(n, 5) for n in range(3, 5)],
                [(n, 3) for n in range(6, 9)],
        [(n, 4) for n in range(6, 9)],
        [(n, 5) for n in range(6, 9)],
        
        

        
        [(n, 6) for n in range(6, 9)],
        [(n, 7) for n in range(6, 15)],
        [(n, 7) for n in range(3, 4)],
[(4,8),(14,8),(4,7)],
[(14,9),(3,2),(7,7),(13,6)],
        [(n, 9) for n in range(1, 12)],
    ]

    lava_position = [(3, 7), (14, 9)]
    ice_position = []  
    ice_blocks = set(ice_position)
    blocks_transform_position = [(3,2),(7,7),(13,6)]  
    aqua_position = [] 
    timer_position = [] 
    timer = []         

    valid_blocks = {pos for group in block_position for pos in group}

    house_x, house_y = 3, 5
    player_grid_x, player_grid_y = 7, 4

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
