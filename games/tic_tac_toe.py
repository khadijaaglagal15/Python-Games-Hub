"""Tic-Tac-Toe: the player (X) against the computer (O). Logic only."""

import random

from core.game import Game


class TicTacToe(Game):
    name = "Tic-Tac-Toe"
    description = "Align three X before the computer aligns three O."
    LINES = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
             (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))

    def __init__(self, rng=None):
        self.rng = rng or random.Random()
        super().__init__()

    def reset_game(self):
        super().reset_game()
        self.board = [""] * 9  # cells 0..8, row by row
        self.moves = 0         # moves made by the player
        self.outcome = ""

    def play(self, cell):
        """Play X in a cell, then let the computer answer."""
        if self.status != "running" or self.outcome:
            raise RuntimeError("The game is not running.")
        if cell not in range(9) or self.board[cell]:
            raise ValueError("Choose an empty cell.")
        self.board[cell] = "X"
        self.moves += 1
        self._update_outcome()
        if not self.outcome:
            self.board[self._computer_cell()] = "O"
            self._update_outcome()
        return self.outcome

    def winner(self):
        for a, b, c in self.LINES:
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                return self.board[a]
        return ""

    def _update_outcome(self):
        winner = self.winner()
        if winner:
            self.outcome = "win" if winner == "X" else "loss"
        elif all(self.board):
            self.outcome = "draw"

    def _computer_cell(self):
        """Win if possible, else block, else center, else random."""
        for mark in ("O", "X"):
            for line in self.LINES:
                values = [self.board[i] for i in line]
                if values.count(mark) == 2 and "" in values:
                    return line[values.index("")]
        if not self.board[4]:
            return 4
        return self.rng.choice([i for i in range(9) if not self.board[i]])

    def calculate_score(self):
        return {"win": 100, "draw": 50}.get(self.outcome, 0)

    def metrics(self):
        return {"moves": self.moves}
