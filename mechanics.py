from typing import Tuple
from game_state import GameState, Pos


def is_free_cell(state: GameState, x: int, y: int) -> bool:
    pos = (x, y)

    if pos not in state.valid_blocks:
        return False

    if pos in state.doors and not state.doors_open:
        return False

    if pos in state.timer_position:
        return False
    if pos in state.ice_blocks:
        return False
    if pos in state.lava_position:
        return False
    if pos in state.background:
        return False
    if pos in state.blocks_transform_position:
        return False

    return True

def try_push_block(state: GameState, dx: int, dy: int) -> bool:
    px, py = state.player_grid_x, state.player_grid_y
    next_cell = (px + dx, py + dy)
    push_target = (px + 2 * dx, py + 2 * dy)

    if next_cell not in state.blocks_transform_position:
        return False

    if push_target in state.lava_position:
        lava_new = (push_target[0] + dx, push_target[1] + dy)

        if lava_new not in state.valid_blocks:
            state.lava_position.remove(push_target)
        else:
            state.lava_position.remove(push_target)
            # state.lava_position.append(lava_new)
    if push_target in state.aqua_position:
        aqua_new = (push_target[0] + dx, push_target[1] + dy)

        if aqua_new not in state.valid_blocks:
            state.aqua_position.remove(push_target)
        else:
            state.aqua_position.remove(push_target)
            # state.aqua_position.append(aqua_new)

    if not is_free_cell(state, push_target[0], push_target[1]):
        return False

    state.blocks_transform_position.remove(next_cell)
    state.blocks_transform_position.append(push_target)
    return True

def timermove(state: GameState) -> None:

    new_timer = []
    new_positions = []

    for t, pos in zip(state.timer, state.timer_position):
        if t > 1:
            new_timer.append(t - 1)
            new_positions.append(pos)

    state.timer = new_timer
    state.timer_position = new_positions


def lava_move(state: GameState) -> None:

    move = [(0, 1), (-1, 0), (0, -1), (1, 0)]
    current = set(state.lava_position)
    new_positions = set(current)

    for (lx, ly) in current:
        for (dx, dy) in move:
            new_cell = (lx + dx, ly + dy)

            if new_cell not in state.valid_blocks:
                continue
            if new_cell in state.timer_position:
                continue
            if new_cell in state.blocks_transform_position:
                continue
            if new_cell in state.ice_blocks:
                continue

            if new_cell in state.aqua_position:
                if new_cell not in state.background:
                    state.background.append(new_cell)
                state.aqua_position.remove(new_cell)
                continue

            new_positions.add(new_cell)

    state.lava_position = list(new_positions)


def aqua_move(state: GameState) -> None:

    move = [(0, 1), (-1, 0), (0, -1), (1, 0)]
    current = set(state.aqua_position)
    new_positions = set(current)

    for (ax, ay) in current:
        for (dx, dy) in move:
            new_cell = (ax + dx, ay + dy)

            if new_cell not in state.valid_blocks:
                continue
            if new_cell in state.timer_position:
                continue
            if new_cell in state.ice_blocks:
                continue
            if new_cell in state.blocks_transform_position:
                continue

            if new_cell in state.lava_position:
                if new_cell not in state.background:
                    state.background.append(new_cell)
                state.lava_position.remove(new_cell)
                continue

            new_positions.add(new_cell)

    state.aqua_position = list(new_positions)

def handle_player_move(state: GameState, dx: int, dy: int) -> None:
    if dx == 0 and dy == 0:
        return

    new_x = state.player_grid_x + dx
    new_y = state.player_grid_y + dy

    if (new_x, new_y) in state.keys:
        state.keys.remove((new_x, new_y))
        state.doors_open = True  
    if (new_x, new_y) in state.blocks_transform_position:
        if try_push_block(state, dx, dy):
            state.player_grid_x, state.player_grid_y = new_x, new_y
        return

    if is_free_cell(state, new_x, new_y):
        state.player_grid_x, state.player_grid_y = new_x, new_y

def update_game_logic(state: GameState, dx: int, dy: int) -> None:
    lava_move(state)
    aqua_move(state)
    timermove(state)
    handle_player_move(state, dx, dy)
