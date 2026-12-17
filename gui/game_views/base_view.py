"""Common layout of the four game screens."""

from tkinter import ttk


class GameView(ttk.Frame):
    key = ""
    help_text = ""

    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.game = app.manager.start(self.key)
        ttk.Label(self, text=self.game.name, style="Title.TLabel").pack()
        ttk.Label(self, text=self.help_text).pack(pady=4)
        self.message = ttk.Label(self, font=("Segoe UI", 13, "bold"))
        self.message.pack(pady=6)
        ttk.Button(self, text="New game", command=lambda: app.open_game(self.key)).pack(side="bottom", pady=6)

    def check_over(self):
        """Save the session once and show the result. Return True if over."""
        if not self.game.outcome:
            return False
        if self.game.status == "running":
            record = self.app.manager.finish(self.game.outcome)
            title = {"win": "You win!", "loss": "You lose.", "draw": "Draw.",
                     "game_over": "Game over."}[record["result"]]
            saved = "" if not self.app.scores.error else " (not saved: close scores.csv)"
            self.message.config(text=f"{title} Score: {record['score']}{saved}")
        return True
