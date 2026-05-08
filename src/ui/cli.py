from typing import Tuple
from src.types.game import Board, Player, GameState


def display_board(board: Board) -> None:
    print("\n  0 1 2")
    for i, row in enumerate(board):
        print(f"{i} {'|'.join(cell.name for cell in row)}")
        if i < 2:
            print("  -----")
    print()


def get_player_input(player: Player) -> Tuple[int, int]:
    while True:
        try:
            user_input = input(f"Player {player.name}, enter your move (row col): ")
            parts = user_input.strip().split()
            if len(parts) != 2:
                raise ValueError("Please enter two numbers separated by space")
            row, col = int(parts[0]), int(parts[1])
            if row < 0 or row > 2 or col < 0 or col > 2:
                raise ValueError("Row and column must be between 0 and 2")
            return (row, col)
        except ValueError as e:
            print(f"Invalid input: {e}. Please try again.")


def display_message(message: str) -> None:
    print(message)


def display_game_state(game: GameState) -> None:
    display_board(game.board)
    if game.winner:
        display_message(f"Player {game.winner.name} wins!")
    elif game.is_draw:
        display_message("It's a draw!")
    else:
        display_message(f"Player {game.current_player.name}'s turn")
