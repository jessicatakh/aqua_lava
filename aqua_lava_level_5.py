
from game_state import GameState


def make_level5() -> GameState:

    block_position = [
[        (n, 1) for n in range(1,15)],
[        (n, 2) for n in range(1,7)],
[        (n, 3) for n in range(1,13)],[(14,3)],
[        (n, 4) for n in range(1,15)],
[        (n, 5) for n in range(1,15)],
[        (n, 6) for n in range(1,15)],
[        (n, 7) for n in range(1,4)],
[        (n, 8) for n in range(1,4)],
[        (n, 9) for n in range(1,4)],
[(6,7)],
[        (n, 8) for n in range(5,8)],
[        (n, 9) for n in range(5,8)],
[        (n, 7) for n in range(9,15)],
[        (n, 8) for n in range(9,15)],
[        (n, 9) for n in range(9,15)],






    ]

    lava_position = [ (12, 1)]
    ice_position = []  
    ice_blocks = set(ice_position)
    blocks_transform_position = [(6,6)]  
    aqua_position = [(6,7),(5,8),(6,8),(7,8),(5,9),(6,9),(7,9)] 
    timer_position = [] 
    timer = []         

    valid_blocks = {pos for group in block_position for pos in group}

    house_x, house_y = 14, 3
    player_grid_x, player_grid_y = 2, 8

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
