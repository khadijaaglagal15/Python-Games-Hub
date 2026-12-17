import tkinter as tk
from datetime import datetime

from gui.game_views.base_view import GameView

CELL = 18
DELAY_MS = 130


class SnakeView(GameView):
    key = "snake"
    help_text = "Press an arrow key to start."

    def __init__(self, app):
        super().__init__(app)
        self.job = None
        self.canvas = tk.Canvas(self, width=CELL * self.game.width, height=CELL * self.game.height,
                                background="#1e1e2e", highlightthickness=2)
        self.canvas.pack()
        for name in ("Up", "Down", "Left", "Right"):
            app.bind(f"<{name}>", lambda event, d=name.lower(): self.turn(d))
        self.draw()

    def turn(self, direction):
        if self.game.outcome:
            return
        self.game.play(direction)
        if self.job is None:
            self.game.start_time = datetime.now()  # ignore the waiting time
            self.tick()

    def tick(self):
        alive = self.game.step()
        self.draw()
        if alive:
            self.message.config(text=f"Food eaten: {self.game.food_eaten}")
            self.job = self.after(DELAY_MS, self.tick)
        else:
            self.check_over()

    def draw(self):
        self.canvas.delete("all")
        cells = [(c, "#66bb6a") for c in self.game.body]
        if self.game.food:
            cells.append((self.game.food, "#ef5350"))
        for (x, y), color in cells:
            self.canvas.create_rectangle(x * CELL + 3, y * CELL + 3, (x + 1) * CELL + 1,
                                         (y + 1) * CELL + 1, fill=color, outline="")

    def destroy(self):
        if self.job:
            self.after_cancel(self.job)
        for name in ("Up", "Down", "Left", "Right"):
            self.app.unbind(f"<{name}>")
        super().destroy()
