
from game_state import GameState


def make_level1() -> GameState:

    block_position = [
        [(n, 3) for n in range(1, 9)],
        [(n, 4) for n in range(1, 15)],
        [(n, 5) for n in range(1, 9)],
        [(n, 6) for n in range(1, 9)],
        [(n, 7) for n in range(2, 9)],
        [(n, 8) for n in range(3, 9)],
        [(n, 6) for n in range(10, 15)],
        [(n, 7) for n in range(10, 15)],
        [(n, 8) for n in range(10, 15)],
    ]

    lava_position = [(4, 8), (12, 7)]
    ice_position = []  
    ice_blocks = set(ice_position)
    blocks_transform_position = [] 
    aqua_position = [] 
    timer_position = [] 
    timer = []        
    keys=[]
    doors=[]
 

    valid_blocks = {pos for group in block_position for pos in group}

    house_x, house_y = 14, 4
    player_grid_x, player_grid_y = 4, 4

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
        keys=keys,
        doors=doors,
        state="play",
    )
