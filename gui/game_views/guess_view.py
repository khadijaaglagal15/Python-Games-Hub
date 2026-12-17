import tkinter as tk

from gui.game_views.base_view import GameView

BG = "#f4f6fb"
BLUE, GREEN, ORANGE, RED = "#283593", "#2e7d32", "#ef6c00", "#c62828"


class GuessView(GameView):
    key = "guess"
    help_text = "Pick a level, type a number and press Enter."

    def __init__(self, app):
        super().__init__(app)
        levels = tk.Frame(self, background=BG)
        levels.pack(pady=4)
        self.level = tk.StringVar(value=self.game.difficulty)
        self.radios = []
        for name, (maximum, tries) in self.game.LEVELS.items():
            radio = tk.Radiobutton(levels, text=f"{name.title()}  1-{maximum}", value=name,
                                   variable=self.level, command=self.change_level, indicatoron=False,
                                   font=("Segoe UI", 13, "bold"), width=14, pady=8,
                                   background="white", selectcolor="#c5cae9", cursor="hand2")
            radio.pack(side="left", padx=4)
            self.radios.append(radio)

        self.banner = tk.Label(self, font=("Segoe UI", 20, "bold"), foreground="white",
                               background=BLUE, pady=14)
        self.banner.pack(fill="x", pady=10)

        row = tk.Frame(self, background=BG)
        row.pack(pady=4)
        self.entry = tk.Entry(row, font=("Segoe UI", 32, "bold"), width=6, justify="center",
                              relief="solid", borderwidth=2)
        self.entry.pack(side="left", padx=10)
        self.entry.bind("<Return>", self.guess)
        self.entry.focus()
        tk.Button(row, text="Guess", command=self.guess, font=("Segoe UI", 18, "bold"), width=8,
                  background=BLUE, foreground="white", cursor="hand2").pack(side="left", fill="y")

        self.range_label = tk.Label(self, font=("Segoe UI", 14), background=BG)
        self.range_label.pack(pady=(10, 2))
        self.tries_label = tk.Label(self, font=("Segoe UI", 20), foreground=BLUE, background=BG)
        self.tries_label.pack()
        tk.Label(self, text="Your guesses", font=("Segoe UI", 12, "bold"), background=BG).pack()
        self.history = tk.Frame(self, background=BG)
        self.history.pack(pady=4)
        self.start_level()

    def start_level(self):
        self.low, self.high = 1, self.game.maximum
        self.show_banner("Guess the secret number!", BLUE)
        self.show_progress()

    def show_banner(self, text, color):
        self.banner.config(text=text, background=color)

    def show_progress(self):
        left = self.game.max_attempts - self.game.attempts
        self.range_label.config(text=f"The number is between {self.low} and {self.high}")
        self.tries_label.config(text="\u25cf " * left + "\u25cb " * self.game.attempts)

    def change_level(self):
        self.game.set_difficulty(self.level.get())
        self.start_level()

    def guess(self, event=None):
        if self.game.outcome:
            return
        try:
            answer = self.game.play(self.entry.get())
        except ValueError as problem:
            self.show_banner(str(problem), RED)
            return
        number = int(self.entry.get())
        self.entry.delete(0, "end")
        for radio in self.radios:
            radio.config(state="disabled")
        secret = self.game.secret
        arrow = "\u2713" if number == secret else "\u2191" if number < secret else "\u2193"
        color = GREEN if number == secret else ORANGE
        tk.Label(self.history, text=f"{number} {arrow}", font=("Segoe UI", 12, "bold"),
                 foreground="white", background=color, width=5, pady=4).pack(side="left", padx=2)
        if number < secret:
            self.low = max(self.low, number + 1)
        elif number > secret:
            self.high = min(self.high, number - 1)
        else:
            self.low = self.high = secret
        self.show_progress()
        if answer == "correct":
            self.show_banner(f"Correct! It was {secret}", GREEN)
        elif answer == "lost":
            self.show_banner(f"No attempts left. It was {secret}", RED)
        else:
            self.show_banner("\u2191 Go HIGHER" if answer == "higher" else "\u2193 Go LOWER", ORANGE)
        self.check_over()
