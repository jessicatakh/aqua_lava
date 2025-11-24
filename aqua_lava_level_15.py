from game_state import GameState


def make_level15() -> GameState:
    block_position = [
        [(n, 1) for n in range(1, 4)],
        [(n, 1) for n in range(5, 12)],
        [(13, 1)],
        [(n, 2) for n in range(1, 4)],
        [(n, 2) for n in range(5, 12)],
        [(13, 2)],
        [(n, 3) for n in range(1, 4)],
        [(n, 3) for n in range(5, 15)],
        [(1, 4)],
        [(1, 6)],
        [(n, 4) for n in range(6, 15)],
        [(n, 5) for n in range(1, 15)],
        [(n, 6) for n in range(6, 15)],
        [(n, 7) for n in range(1, 4)],
        [(n, 7) for n in range(5, 15)],
        [(n, 8) for n in range(1, 4)],
        [(n, 8) for n in range(1, 15)],
        [(n, 9) for n in range(1, 4)],
        [(n, 9) for n in range(5, 15)],
    ]

    ice_position = [(6, 6), (6, 4)]
    lava_position = [(3, 5)]
    valid_blocks = {pos for group in block_position for pos in group}
    ice_blocks = set(ice_position)
    blocks_transform_position = [(10, 2), (10, 8)]
    aqua_position = [(13, 1)]
    timer_position = [(4, 5), (2, 5), (13, 2), (8, 5), (4, 8)]
    timer = [28, 35, 13, 28, 35]

    house_x, house_y = 2, 2
    player_grid_x, player_grid_y = 11, 5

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
