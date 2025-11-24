
from libmambapy import Key
from game_state import GameState


def make_level6() -> GameState:

    block_position = [
[        (n, 1) for n in range(1,12)],[(14,1)],
[        (n, 2) for n in range(8,12)],
[        (n, 3) for n in range(3,13)],[(1,3)],
[        (n, 4) for n in range(3,13)],[(1,4)],
[        (n, 5) for n in range(3,13)],[(1,5)],
[        (n, 6) for n in range(3,13)],[(1,6)],
[        (n, 7) for n in range(3,13)],[(1,7)],
[        (n, 8) for n in range(9,12)],[(1,8)],
[        (n, 9) for n in range(1,12)],[(14,9)],







    ]

    lava_position = [ (1, 1),(1,3)]
    ice_position = []  
    ice_blocks = set(ice_position)
    blocks_transform_position = [(9,5),(9,3)]  
    aqua_position = [(14,1),(14,9)] 
    timer_position = [] 
    timer = []         
    Keys=[(4,5)]
    doors=[(11,5)]

    valid_blocks = {pos for group in block_position for pos in group}

    house_x, house_y = 11, 5
    player_grid_x, player_grid_y = 9, 2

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
        keys=Keys,
        doors=doors
    )
