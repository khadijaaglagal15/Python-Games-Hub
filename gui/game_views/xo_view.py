import tkinter as tk

from gui.game_views.base_view import GameView


class XoView(GameView):
    key = "xo"
    help_text = "You are X. Click an empty cell."

    def __init__(self, app):
        super().__init__(app)
        grid = tk.Frame(self)
        grid.pack(pady=10)
        self.cells = []
        for i in range(9):
            button = tk.Button(grid, width=4, height=1, font=("Segoe UI", 28, "bold"),
                               command=lambda c=i: self.click(c))
            button.grid(row=i // 3, column=i % 3, padx=2, pady=2)
            self.cells.append(button)

    def click(self, cell):
        if self.game.outcome or self.game.board[cell]:
            return
        self.game.play(cell)
        for button, mark in zip(self.cells, self.game.board):
            button.config(text=mark)
        self.check_over()
