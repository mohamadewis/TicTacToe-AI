def create_board():
    """Create an empty 3x3 game board."""
    return [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

def print_board(board):
    """Print the board in the terminal."""
    for i, row in enumerate(board):
        print(" | ".join(row))

        if i < 2:
            print("-----------")

def is_valid_move(board, row, col):
    """Check whether a move is valid."""

    # Check board dimensions
    if not isinstance(board, list) or len(board) != 3:
        return False

    if any(not isinstance(r, list) or len(r) != 3 for r in board):
        return False

    # Check coordinates
    if type(row) is not int or type(col) is not int:
        return False

    if not (0 <= row < 3 and 0 <= col < 3):
        return False

    # Check whether the cell is empty
    return board[row][col] == " "


def make_move(board, row, col, player):
    """Place X or O on the board."""

    if player not in ("X", "O"):
        return False

    if not is_valid_move(board, row, col):
        return False

    board[row][col] = player

    return True


def get_available_moves(board):
    """Return all available (row, col) positions."""

    if not isinstance(board, list) or len(board) != 3:
        return []

    if any(not isinstance(r, list) or len(r) != 3 for r in board):
        return []

    available_moves = []

    for row in range(3):
        for col in range(3):

            if board[row][col] == " ":
                available_moves.append((row, col))

    return available_moves