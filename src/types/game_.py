from dataclasses import dataclass
from enum import Enum
from typing import List, Optional, Tuple


class Cell(Enum):
    EMPTY = 0
    X = 1
    O = 2


class Player(Enum):
    X = 1
    O = 2


Board = List[List[Cell]]


@dataclass
class GameState:
    board: Board
    current_player: Player
    winner: Optional[Player]
    is_draw: bool
    move_history: List[Tuple[int, int]]


@dataclass
class Move:
    player: Player
    row: int
    col: int


@dataclass
class Position:
    row: int
    col: int
