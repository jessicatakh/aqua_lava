"""Breadth-first search solver with instrumentation metrics for Aqua & Lava levels."""
import time
import importlib
from collections import deque
from typing import Callable, Deque, Dict, List, Tuple

from game_state import GameState
from mechanics import update_game_logic

Move = Tuple[str, int, int]
MOVES: List[Move] = [
    ("UP", 0, -1),
    ("DOWN", 0, 1),
    ("LEFT", -1, 0),
    ("RIGHT", 1, 0),
]

LEVEL_LOADERS: List[Tuple[str, str]] = [
    ("aqua_lava_level_1", "make_level1"),
    ("aqua_lava_level_2", "make_level2"),
    ("aqua_lava_level_3", "make_level3"),
    ("aqua_lava_level_4", "make_level4"),
    ("aqua_lava_level_5", "make_level5"),
    ("aqua_lava_level_6", "make_level6"),
    ("aqua_lava_level_7", "make_level7"),
    ("aqua_lava_level_15", "make_level15"),
]


def clone_state(state: GameState) -> GameState:
    """Create a deep copy of a :class:`GameState` suitable for search."""
    return GameState(
        block_position=[list(group) for group in state.block_position],
        ice_position=list(state.ice_position),
        lava_position=list(state.lava_position),
        valid_blocks=set(state.valid_blocks),
        ice_blocks=set(state.ice_blocks),
        blocks_transform_position=list(state.blocks_transform_position),
        aqua_position=list(state.aqua_position),
        timer_position=list(state.timer_position),
        timer=list(state.timer),
        background=list(state.background),
        keys=list(state.keys),
        doors=list(state.doors),
        doors_open=state.doors_open,
        house_x=state.house_x,
        house_y=state.house_y,
        player_grid_x=state.player_grid_x,
        player_grid_y=state.player_grid_y,
        state=state.state,
    )


def state_signature(state: GameState) -> Tuple:
    """Return a hashable signature representing a game state for BFS."""
    return (
        state.player_grid_x,
        state.player_grid_y,
        tuple(sorted(state.lava_position)),
        tuple(sorted(state.aqua_position)),
        tuple(sorted(state.blocks_transform_position)),
        tuple(sorted(state.background)),
        tuple(sorted(state.ice_blocks)),
        tuple(sorted(state.timer_position)),
        tuple(state.timer),
        tuple(sorted(state.keys)),
        tuple(sorted(state.doors)),
        state.doors_open,
    )


def apply_move(state: GameState, move: Move) -> GameState | None:
    """Return the next state after applying a move or ``None`` if invalid."""
    name, dx, dy = move
    next_state = clone_state(state)
    update_game_logic(next_state, dx, dy)

    if (next_state.player_grid_x, next_state.player_grid_y) in next_state.lava_position:
        return None

    # Ignore moves that leave the player in the exact same position; they do not progress search.
    if (next_state.player_grid_x, next_state.player_grid_y) == (
        state.player_grid_x,
        state.player_grid_y,
    ):
        return None

    return next_state


def bfs_solve(initial_state: GameState) -> Dict:
    """Run BFS from the initial state and return metrics and the solution path."""
    start_time = time.perf_counter()
    queue: Deque[Tuple[GameState, List[str]]] = deque()
    queue.append((clone_state(initial_state), []))
    visited = set()

    generated_states = 1  # initial state
    expanded_states = 0

    while queue:
        current, path = queue.popleft()
        expanded_states += 1
        signature = state_signature(current)
        if signature in visited:
            continue
        visited.add(signature)

        if (current.player_grid_x, current.player_grid_y) == (
            current.house_x,
            current.house_y,
        ):
            end_time = time.perf_counter()
            return {
                "execution_time_seconds": end_time - start_time,
                "generated_states": generated_states,
                "expanded_states": expanded_states,
                "solution_length": len(path),
                "solution_path": path,
            }

        for move in MOVES:
            next_state = apply_move(current, move)
            if next_state is None:
                continue
            queue.append((next_state, path + [move[0]]))
            generated_states += 1

    end_time = time.perf_counter()
    return {
        "execution_time_seconds": end_time - start_time,
        "generated_states": generated_states,
        "expanded_states": expanded_states,
        "solution_length": None,
        "solution_path": [],
    }


def load_level(level_index: int) -> GameState:
    if level_index < 0 or level_index >= len(LEVEL_LOADERS):
        raise ValueError(f"Level index out of range: {level_index}")

    module_name, loader_name = LEVEL_LOADERS[level_index]
    module = importlib.import_module(module_name)
    loader: Callable[[], GameState] = getattr(module, loader_name)
    return loader()


def print_metrics(metrics: Dict) -> None:
    print(f"مدة التنفيذ (ثواني): {metrics['execution_time_seconds']:.6f}")
    print(f"عدد الحالات المولدة: {metrics['generated_states']}")
    print(f"عدد الحالات المكتشفة: {metrics['expanded_states']}")
    if metrics["solution_length"] is None:
        print("لم يتم العثور على حل")
    else:
        print(f"طول المسار المكتشف: {metrics['solution_length']}")
        print("المسار: " + " -> ".join(metrics["solution_path"]))


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Run BFS solver for Aqua & Lava levels.")
    parser.add_argument(
        "level",
        type=int,
        default=1,
        help="رقم المرحلة المراد حلها (يبدأ من 1)",
    )
    args = parser.parse_args()

    state = load_level(args.level - 1)
    metrics = bfs_solve(state)
    print_metrics(metrics)
