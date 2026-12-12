"""
main.py - connects the board, rules, AI and UI, and runs the game loop.
"""
import tkinter as tk

from board import create_board, make_move
from rules import check_winner, is_game_over
from ai import get_best_move, AI_PLAYER, HUMAN_PLAYER
from ui import GameUI

# Short pause before the computer plays (milliseconds)
AI_DELAY_MS = 400


class TicTacToeGame:

    def __init__(self, root):
        self.root = root

        self.board = create_board()
        self.current_player = HUMAN_PLAYER
        self.game_over = False
        self.pending_ai_move = None  # id of the scheduled computer move

        self.ui = GameUI(
            root,
            on_cell_click=self.handle_cell_click,
            on_restart=self.handle_restart
        )

    def handle_cell_click(self, row, col):
        """Play the human move when a cell is clicked."""
        if self.game_over or self.current_player != HUMAN_PLAYER:
            return

        # make_move returns False if the cell is already taken
        if not make_move(self.board, row, col, HUMAN_PLAYER):
            return

        self.ui.update_board(self.board)

        if self.finish_if_over():
            return

        self.current_player = AI_PLAYER
        self.ui.set_status("Computer is thinking...")
        self.pending_ai_move = self.root.after(AI_DELAY_MS, self.play_ai_turn)

    def play_ai_turn(self):
        """Ask the AI for a move and play it."""
        self.pending_ai_move = None

        # The UI uses "Easy", the AI expects "easy"
        difficulty = self.ui.difficulty.get().lower()
        move = get_best_move(self.board, difficulty)

        if move is None:
            return

        row, col = move
        make_move(self.board, row, col, AI_PLAYER)
        self.ui.update_board(self.board)

        if self.finish_if_over():
            return

        self.current_player = HUMAN_PLAYER
        self.ui.set_status("Player X Turn")

    def finish_if_over(self):
        """If the game has ended, show the result and lock the board."""
        if not is_game_over(self.board):
            return False

        self.game_over = True
        winner = check_winner(self.board)

        if winner == HUMAN_PLAYER:
            self.ui.set_status("You Win!")
        elif winner == AI_PLAYER:
            self.ui.set_status("Computer Wins!")
        else:
            self.ui.set_status("It's a Draw!")

        for button_row in self.ui.buttons:
            for button in button_row:
                button.config(state="disabled")

        return True

    def handle_restart(self):
        """Reset the game. The UI has already cleared its buttons."""
        # Cancel a computer move that has not been played yet
        if self.pending_ai_move is not None:
            self.root.after_cancel(self.pending_ai_move)
            self.pending_ai_move = None

        self.board = create_board()
        self.current_player = HUMAN_PLAYER
        self.game_over = False


def play_game():
    """Start the game window."""
    root = tk.Tk()
    TicTacToeGame(root)
    root.mainloop()


if __name__ == "__main__":
    play_game()



