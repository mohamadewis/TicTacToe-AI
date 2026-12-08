WINNING_LINES = (
    # (Rows)
    ((0, 0), (0, 1), (0, 2)),
    ((1, 0), (1, 1), (1, 2)),
    ((2, 0), (2, 1), (2, 2)),
    # (Columns)
    ((0, 0), (1, 0), (2, 0)),
    ((0, 1), (1, 1), (2, 1)),
    ((0, 2), (1, 2), (2, 2)),
    # (Diagonals)
    ((0, 0), (1, 1), (2, 2)),
    ((0, 2), (1, 1), (2, 0)),
)


def check_winner(board):
    """
        check the board (3x3) and return 'X' or 'O' if there is a winner
        otherwise return None.
    """
    for line in WINNING_LINES:
        (r1, c1), (r2, c2), (r3, c3) = line
        first_cell = board[r1][c1]

        if first_cell != " " and first_cell == board[r2][c2] == board[r3][c3]:
            return first_cell

    return None


def is_board_full(board):
    """
        if there is an empty cell in the board return False ,
        otherwise return True.
    """
    for row in board:
        if " " in row:
            return False
    return True


def is_game_over(board):
    """
        if the game is over
        (either a player has won or the board is full)
        : return True ,
        otherwise : return False.
    """
    return check_winner(board) is not None or is_board_full(board)