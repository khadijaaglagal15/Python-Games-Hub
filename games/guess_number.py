"""Guess the Number: logic only, no Tkinter."""

import random

from core.game import Game


class GuessNumber(Game):
    name = "Guess the Number"
    description = "Find the secret number before you run out of attempts."
    LEVELS = {"easy": (50, 8), "medium": (100, 7), "hard": (500, 9)}  # (maximum, attempts)
    BASE_SCORE = {"easy": 20, "medium": 40, "hard": 80}

    def __init__(self, difficulty="medium", rng=None):
        self.rng = rng or random.Random()
        self.difficulty = difficulty
        super().__init__()

    def reset_game(self):
        super().reset_game()
        self.maximum, self.max_attempts = self.LEVELS[self.difficulty]
        self.secret = self.rng.randint(1, self.maximum)
        self.attempts = 0
        self.outcome = ""  # "win" or "loss" once the game is over

    def set_difficulty(self, difficulty):
        if difficulty not in self.LEVELS:
            raise ValueError("Unknown difficulty.")
        if self.attempts:
            raise RuntimeError("The difficulty cannot change during a game.")
        self.difficulty = difficulty
        self.maximum, self.max_attempts = self.LEVELS[difficulty]
        self.secret = self.rng.randint(1, self.maximum)

    def play(self, value):
        """Return "higher", "lower", "correct" or "lost"."""
        if self.status != "running" or self.outcome:
            raise RuntimeError("The game is not running.")
        try:
            number = int(str(value).strip())
        except ValueError:
            raise ValueError("Please enter a whole number.") from None
        if not 1 <= number <= self.maximum:
            raise ValueError(f"The number must be between 1 and {self.maximum}.")
        self.attempts += 1
        if number == self.secret:
            self.outcome = "win"
            return "correct"
        if self.attempts >= self.max_attempts:
            self.outcome = "loss"
            return "lost"
        return "higher" if number < self.secret else "lower"

    def calculate_score(self):
        if self.outcome != "win":
            return 0
        return self.BASE_SCORE[self.difficulty] + (self.max_attempts - self.attempts) * 10

    def metrics(self):
        return {"attempts": self.attempts, "difficulty": self.difficulty}
