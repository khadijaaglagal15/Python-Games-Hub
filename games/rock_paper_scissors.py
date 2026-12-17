"""Rock Paper Scissors: logic only, no Tkinter."""

import random

from core.game import Game


class RockPaperScissors(Game):
    name = "Rock Paper Scissors"
    description = "A match of 5 rounds against the computer."
    CHOICES = ("rock", "paper", "scissors")
    BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
    TOTAL_ROUNDS = 5

    def __init__(self, rng=None):
        self.rng = rng or random.Random()
        super().__init__()

    def reset_game(self):
        super().reset_game()
        self.wins = self.losses = self.draws = 0
        self.outcome = ""

    @property
    def rounds(self):
        return self.wins + self.losses + self.draws

    def play(self, choice):
        """Play one round. Return (computer_choice, "win" | "loss" | "draw")."""
        if self.status != "running" or self.outcome:
            raise RuntimeError("The game is not running.")
        if choice not in self.CHOICES:
            raise ValueError("Choose rock, paper or scissors.")
        computer = self.rng.choice(self.CHOICES)
        if choice == computer:
            self.draws += 1
            result = "draw"
        elif self.BEATS[choice] == computer:
            self.wins += 1
            result = "win"
        else:
            self.losses += 1
            result = "loss"
        if self.rounds == self.TOTAL_ROUNDS:
            if self.wins > self.losses:
                self.outcome = "win"
            elif self.losses > self.wins:
                self.outcome = "loss"
            else:
                self.outcome = "draw"
        return computer, result

    def calculate_score(self):
        return self.wins * 20 + self.draws * 5

    def metrics(self):
        return {"rounds": self.rounds}
