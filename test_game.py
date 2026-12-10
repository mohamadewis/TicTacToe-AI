import unittest

from board import (
    create_board,
    is_valid_move,
    make_move,
    get_available_moves
)

from rules import (
    check_winner,
    is_board_full,
    is_game_over
)

from ai import get_best_move


class TestBoard(unittest.TestCase):

    def test_create_board(self):
        board = create_board()

        self.assertEqual(len(board), 3)
        self.assertEqual(len(board[0]), 3)
        self.assertEqual(board[0][0], " ")


    def test_valid_move(self):
        board = create_board()

        self.assertTrue(is_valid_move(board, 0, 0))


    def test_invalid_move_occupied(self):
        board = create_board()

        make_move(board, 0, 0, "X")

        self.assertFalse(is_valid_move(board, 0, 0))


    def test_make_move(self):
        board = create_board()

        result = make_move(board, 1, 1, "X")

        self.assertTrue(result)
        self.assertEqual(board[1][1], "X")


    def test_available_moves(self):
        board = create_board()

        moves = get_available_moves(board)

        self.assertEqual(len(moves), 9)



class TestRules(unittest.TestCase):

    def test_x_winner(self):
        board = [
            ["X", "X", "X"],
            [" ", "O", " "],
            [" ", " ", " "]
        ]

        self.assertEqual(check_winner(board), "X")


    def test_o_winner(self):
        board = [
            ["O", "X", " "],
            ["O", "X", " "],
            ["O", " ", " "]
        ]

        self.assertEqual(check_winner(board), "O")


    def test_no_winner(self):
        board = [
            ["X", "O", "X"],
            ["O", "X", "O"],
            ["O", "X", " "]
        ]

        self.assertIsNone(check_winner(board))


    def test_board_full(self):
        board = [
            ["X", "O", "X"],
            ["O", "X", "O"],
            ["O", "X", "O"]
        ]

        self.assertTrue(is_board_full(board))


    def test_game_over(self):
        board = [
            ["X", "X", "X"],
            ["O", " ", " "],
            [" ", " ", " "]
        ]

        self.assertTrue(is_game_over(board))



class TestAI(unittest.TestCase):

    def test_ai_valid_move(self):
        board = create_board()

        move = get_best_move(board)

        self.assertIsNotNone(move)
        self.assertIn(move, get_available_moves(board))


    def test_ai_winning_move(self):
        board = [
            ["O", "O", " "],
            ["X", "X", " "],
            [" ", " ", " "]
        ]

        move = get_best_move(board)

        self.assertEqual(move, (0, 2))


    def test_ai_blocks_player(self):
        board = [
            ["X", "X", " "],
            ["O", " ", " "],
            [" ", " ", " "]
        ]

        move = get_best_move(board)

        self.assertEqual(move, (0, 2))


    def test_ai_no_available_moves(self):
        board = [
            ["X", "O", "X"],
            ["X", "O", "O"],
            ["O", "X", "X"]
        ]

        move = get_best_move(board)

        self.assertIsNone(move)


    def test_ai_does_not_change_board(self):
        board = create_board()

        original_board = [row.copy() for row in board]

        get_best_move(board)

        self.assertEqual(board, original_board)



if __name__ == "__main__":
    unittest.main()