import random

from board import get_available_moves
from rules import check_winner

AI_PLAYER = "O"
HUMAN_PLAYER = "X"

# Search depth for each difficulty level
DIFFICULTY_DEPTH = {
    "easy": 1,
    "medium": 3,
    "hard": 9,
}

# Current search depth, set by get_best_move()
max_depth = 9


def minimax(board, depth, is_maximizing, alpha, beta):
    """
        Return the score of the board from the computer point of view
        using minimax with alpha-beta pruning.
    """
    winner = check_winner(board)

    if winner == AI_PLAYER:
        return 10 - depth

    if winner == HUMAN_PLAYER:
        return depth - 10

    if depth >= max_depth:
        return 0

    moves = get_available_moves(board)

    if not moves:
        return 0

    # Try the middle moves first (better pruning)
    moves.sort(key=lambda move: abs(move[0] - 1) + abs(move[1] - 1))

    if is_maximizing:
        best_score = -1000

        for row, col in moves:
            board[row][col] = AI_PLAYER
            score = minimax(board, depth + 1, False, alpha, beta)
            board[row][col] = " "

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)

            # Beta cut-off
            if beta <= alpha:
                break

        return best_score

    best_score = 1000

    for row, col in moves:
        board[row][col] = HUMAN_PLAYER
        score = minimax(board, depth + 1, True, alpha, beta)
        board[row][col] = " "

        best_score = min(best_score, score)
        beta = min(beta, best_score)

        # Alpha cut-off
        if beta <= alpha:
            break

    return best_score


def get_best_move(board, difficulty="hard"):
    """
        Return the best move for the computer as (row, col),
        or None if there is no empty cell.
    """
    global max_depth

    moves = get_available_moves(board)

    if not moves:
        return None

    # Take a winning move if there is one
    for row, col in moves:
        board[row][col] = AI_PLAYER
        is_win = check_winner(board) == AI_PLAYER
        board[row][col] = " "

        if is_win:
            return (row, col)

    # Block the opponent winning move
    for row, col in moves:
        board[row][col] = HUMAN_PLAYER
        is_danger = check_winner(board) == HUMAN_PLAYER
        board[row][col] = " "

        if is_danger:
            return (row, col)

    # Easy level plays a random move sometimes
    if difficulty == "easy" and random.random() < 0.5:
        return random.choice(moves)

    max_depth = DIFFICULTY_DEPTH.get(difficulty, 9)

    best_score = -1000
    best_move = moves[0]
    alpha, beta = -1000, 1000

    for row, col in moves:
        board[row][col] = AI_PLAYER
        score = minimax(board, 1, False, alpha, beta)
        board[row][col] = " "

        if score > best_score:
            best_score = score
            best_move = (row, col)

        alpha = max(alpha, score)

    return best_move
