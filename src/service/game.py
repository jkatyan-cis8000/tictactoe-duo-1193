import importlib
import sys
from pathlib import Path

types_module_path = str(Path(__file__).parent.parent / "types")
if types_module_path not in sys.path:
    sys.path.insert(0, types_module_path)

types_game = importlib.import_module("game")

Cell = types_game.Cell
Player = types_game.Player
Board = types_game.Board
GameState = types_game.GameState
Move = types_game.Move
Position = types_game.Position


def initialize_game() -> GameState:
    board = [[Cell.EMPTY for _ in range(3)] for _ in range(3)]
    return GameState(
        board=board,
        current_player=Player.X,
        winner=None,
        is_draw=False,
        move_history=[],
    )


def is_valid_move(game: GameState, row: int, col: int) -> bool:
    if not (0 <= row < 3 and 0 <= col < 3):
        return False
    return game.board[row][col] == Cell.EMPTY


def make_move(game: GameState, row: int, col: int) -> GameState:
    new_board = [row.copy() for row in game.board]
    new_board[row][col] = Cell(game.current_player.value)
    new_history = game.move_history + [(row, col)]
    new_winner = check_winner(new_board)
    new_is_draw = is_draw(game) if new_winner is None else False
    next_player = Player.O if game.current_player == Player.X else Player.X
    return GameState(
        board=new_board,
        current_player=next_player,
        winner=new_winner,
        is_draw=new_is_draw,
        move_history=new_history,
    )


def check_winner(board: Board) -> Optional[Player]:
    winning_lines = get_winning_lines()
    for line in winning_lines:
        cells = [board[r][c] for r, c in line]
        if cells[0] != Cell.EMPTY and all(c == cells[0] for c in cells[1:]):
            return Player(cells[0].value)
    return None


def is_draw(game: GameState) -> bool:
    if game.winner is not None:
        return False
    return all(
        game.board[row][col] != Cell.EMPTY
        for row in range(3)
        for col in range(3)
    )


def get_winning_lines() -> List[List[Position]]:
    rows = [[Position(row, col) for col in range(3)] for row in range(3)]
    cols = [[Position(row, col) for row in range(3)] for col in range(3)]
    diagonals = [
        [Position(0, 0), Position(1, 1), Position(2, 2)],
        [Position(0, 2), Position(1, 1), Position(2, 0)],
    ]
    return rows + cols + diagonals
