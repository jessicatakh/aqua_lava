from dataclasses import dataclass, field
from typing import List, Tuple, Set


Pos = Tuple[int, int]


@dataclass
class GameState:
    block_position: List[List[Pos]]
    ice_position: List[Pos]
    lava_position: List[Pos];
    valid_blocks: Set[Pos]
    ice_blocks: Set[Pos]
    blocks_transform_position: List[Pos]
    
    aqua_position: List[Pos]
    timer_position: List[Pos];
    timer: List[int]
    
    
    background: List[Pos] = field(default_factory=list)
    keys: List[Pos] = field(default_factory=list)
    doors: List[Pos] = field(default_factory=list)
    doors_open: bool = False
    house_x: int = 2
    house_y: int = 2
    player_grid_x: int = 11
    player_grid_y: int = 5



    state: str = "play"  
