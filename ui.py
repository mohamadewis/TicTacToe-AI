
import tkinter as tk
from tkinter import ttk


class GameUI:

    def __init__(self, root, on_cell_click=None,
                 on_restart=None, on_difficulty_change=None):

        self.root = root

        self.on_cell_click = on_cell_click
        self.on_restart = on_restart
        self.on_difficulty_change = on_difficulty_change

        # Window settings
        self.root.title("Tic Tac Toe AI")
        self.root.geometry("450x700")
        self.root.resizable(False, False)

        # Game title
        self.title_label = tk.Label(
            root,
            text="Tic Tac Toe AI",
            font=("Arial", 24, "bold")
        )
        self.title_label.pack(pady=20)

        # Difficulty selection
        self.difficulty = tk.StringVar(value="Easy")

        self.difficulty_label = tk.Label(
            root,
            text="Choose Difficulty:",
            font=("Arial", 12)
        )
        self.difficulty_label.pack()

        self.difficulty_menu = ttk.Combobox(
            root,
            textvariable=self.difficulty,
            values=["Easy", "Medium", "Hard"],
            state="readonly"
        )
        self.difficulty_menu.pack(pady=10)

        self.difficulty_menu.bind(
            "<<ComboboxSelected>>",
            self.change_difficulty
        )

        # Game status
        self.status_label = tk.Label(
            root,
            text="Player X Turn",
            font=("Arial", 14, "bold")
        )
        self.status_label.pack(pady=15)

        # Board frame
        self.board_frame = tk.Frame(root)
        self.board_frame.pack(pady=10)

        # Create 3x3 buttons
        self.buttons = []

        for row in range(3):

            button_row = []

            for col in range(3):

                button = tk.Button(
                    self.board_frame,
                    text=" ",
                    font=("Arial", 25, "bold"),
                    width=5,
                    height=1,
                    command=lambda r=row, c=col:
                    self.cell_clicked(r, c)
                )

                button.grid(row=row, column=col, padx=5, pady=5)

                button_row.append(button)

            self.buttons.append(button_row)

        # Restart button
        self.restart_button = tk.Button(
            root,
            text="Restart Game",
            font=("Arial", 13),
            command=self.restart_game
        )
        self.restart_button.pack(pady=20)

    # Handle cell click
    def cell_clicked(self, row, col):

        if self.on_cell_click:
            self.on_cell_click(row, col)
        else:
            self.set_status(
                f"Selected cell: ({row}, {col})"
            )

    # Change difficulty
    def change_difficulty(self, event=None):

        level = self.difficulty.get()

        if self.on_difficulty_change:
            self.on_difficulty_change(level)

    # Update game status
    def set_status(self, message):

        self.status_label.config(text=message)

    # Update board
    def update_board(self, board):

        for row in range(3):
            for col in range(3):

                value = board[row][col]

                self.buttons[row][col].config(
                    text=value
                )

    # Restart game
    def restart_game(self):

        for row in range(3):
            for col in range(3):

                self.buttons[row][col].config(
                    text=" ",
                    state="normal"
                )

        self.set_status("Player X Turn")

        if self.on_restart:
            self.on_restart()


# Run UI independently for testing
if __name__ == "__main__":

    root = tk.Tk()

    game = GameUI(root)

    root.mainloop()
