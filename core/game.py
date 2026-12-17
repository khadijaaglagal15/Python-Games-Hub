"""Base class shared by the four games."""

from abc import ABC, abstractmethod
from datetime import datetime


class Game(ABC):
    name = "Game"
    description = ""

    def __init__(self):
        self.reset_game()

    def reset_game(self):
        """Go back to the initial state. Subclasses call super().reset_game()."""
        self.score = 0
        self.result = ""
        self.status = "ready"
        self.start_time = None
        self.end_time = None

    def start_game(self):
        self.reset_game()
        self.status = "running"
        self.start_time = datetime.now()

    @abstractmethod
    def play(self, *args):
        """Apply one player action (guess, choice, move...)."""

    @abstractmethod
    def calculate_score(self):
        """Return the score of the current session."""

    def end_game(self, result):
        if self.status != "running":
            raise RuntimeError("The game is not running.")
        self.result = result
        self.score = self.calculate_score()
        self.end_time = datetime.now()
        self.status = "finished"

    def duration_seconds(self):
        if self.start_time is None:
            return 0.0
        end = self.end_time or datetime.now()
        return round((end - self.start_time).total_seconds(), 1)

    def metrics(self):
        """Game-specific CSV columns (attempts, moves, rounds, difficulty)."""
        return {}
