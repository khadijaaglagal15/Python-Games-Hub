"""Snake: logic only. The GUI calls step() with after()."""

import random

from core.game import Game


class Snake(Game):
    name = "Snake"
    description = "Eat the food and avoid the walls and your own body."
    DIRECTIONS = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}

    def __init__(self, width=20, height=20, rng=None):
        self.width = width
        self.height = height
        self.rng = rng or random.Random()
        super().__init__()

    def reset_game(self):
        super().reset_game()
        x, y = self.width // 2, self.height // 2
        self.body = [(x, y), (x - 1, y), (x - 2, y)]  # head first
        self.direction = self._next_direction = "right"
        self.food_eaten = 0
        self.moves = 0
        self.outcome = ""
        self.food = self._new_food()

    def _new_food(self):
        free = [(x, y) for x in range(self.width) for y in range(self.height)
                if (x, y) not in self.body]
        return self.rng.choice(free) if free else None

    def play(self, direction):
        """Change direction. A U-turn is ignored."""
        if direction not in self.DIRECTIONS:
            raise ValueError("Unknown direction.")
        dx, dy = self.DIRECTIONS[direction]
        cx, cy = self.DIRECTIONS[self.direction]
        if (dx, dy) != (-cx, -cy):
            self._next_direction = direction

    def step(self):
        """Move one cell. Return False when the game is over."""
        if self.status != "running" or self.outcome:
            return False
        self.direction = self._next_direction
        dx, dy = self.DIRECTIONS[self.direction]
        head = (self.body[0][0] + dx, self.body[0][1] + dy)
        eating = head == self.food
        # The tail moves away unless the snake is eating
        obstacles = self.body if eating else self.body[:-1]
        inside = 0 <= head[0] < self.width and 0 <= head[1] < self.height
        if not inside or head in obstacles:
            self.outcome = "game_over"
            return False
        self.body.insert(0, head)
        self.moves += 1
        if eating:
            self.food_eaten += 1
            self.food = self._new_food()
            if self.food is None:
                self.outcome = "win"
                return False
        else:
            self.body.pop()
        return True

    def calculate_score(self):
        return self.food_eaten * 10

    def metrics(self):
        return {"moves": self.moves}
