
from libmambapy import Key
from game_state import GameState


def make_level8() -> GameState:

    block_position = [
[        (n, 1) for n in range(1,5)],
[        (n, 1) for n in range(7,9)],
[        (n, 2) for n in range(1,14)],
[        (n, 3) for n in range(1,15)],
[        (n, 4) for n in range(1,15)],
[        (n, 5) for n in range(1,15)],
[        (n, 6) for n in range(1,15)],
[        (n, 7) for n in range(1,15)],
[        (n, 8) for n in range(1,14)],
[        (n, 9) for n in range(1,13)],







    ]

    lava_position = [ (14, 5)]
    ice_position = []  
    ice_blocks = set(ice_position)
    blocks_transform_position = [(6,5),(8,5),(7,6),(7,4)]  
    aqua_position = [(7,5)] 
    timer_position = [] 
    timer = []         
    Keys=[(2,2),(2,8)]
    doors=[(7,1)]

    valid_blocks = {pos for group in block_position for pos in group}

    house_x, house_y = 7, 1
    player_grid_x, player_grid_y = 3, 5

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
