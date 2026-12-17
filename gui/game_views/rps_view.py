import tkinter as tk

from gui.game_views.base_view import GameView

BG = "#f4f6fb"
BLUE, GREEN, ORANGE, RED = "#283593", "#2e7d32", "#ef6c00", "#c62828"
ICONS = {"rock": "\u270a", "paper": "\u270b", "scissors": "\u270c"}


class RpsView(GameView):
    key = "rps"
    help_text = "Five rounds. Choose your move."

    def __init__(self, app):
        super().__init__(app)
        arena = tk.Frame(self, background=BG)
        arena.pack(fill="x")
        arena.columnconfigure((0, 2), weight=1, uniform="side")
        self.you = self.make_card(arena, 0, "YOU")
        tk.Label(arena, text="VS", font=("Segoe UI", 18, "bold"), background=BG).grid(row=0, column=1, padx=8)
        self.computer = self.make_card(arena, 2, "COMPUTER")

        self.banner = tk.Label(self, text="Choose rock, paper or scissors", pady=8,
                               font=("Segoe UI", 17, "bold"), foreground="white", background=BLUE)
        self.banner.pack(fill="x", pady=8)

        row = tk.Frame(self, background=BG)
        row.pack()
        self.buttons = []
        for choice in self.game.CHOICES:
            button = tk.Button(row, text=f"{ICONS[choice]}  {choice.title()}", width=11, pady=8,
                               font=("Segoe UI", 15, "bold"), background="white", cursor="hand2",
                               command=lambda c=choice: self.choose(c))
            button.pack(side="left", padx=6)
            self.buttons.append(button)

        rounds = tk.Frame(self, background=BG)
        rounds.pack(pady=8)
        self.chips = []
        for number in range(1, self.game.TOTAL_ROUNDS + 1):
            chip = tk.Label(rounds, text=f"Round {number}\n-", width=10, pady=4,
                            font=("Segoe UI", 11, "bold"), background="#dde1ee")
            chip.pack(side="left", padx=3)
            self.chips.append(chip)
        self.totals = tk.Label(self, font=("Segoe UI", 13), background=BG)
        self.totals.pack()
        self.show_totals()

    def make_card(self, parent, column, title):
        card = tk.Frame(parent, background="white", highlightthickness=5, highlightbackground="#dde1ee")
        card.grid(row=0, column=column, sticky="ew")
        tk.Label(card, text=title, font=("Segoe UI", 13, "bold"), background="white").pack()
        icon = tk.Label(card, text="?", font=("Segoe UI Symbol", 52), height=1, background="white")
        icon.pack()
        name = tk.Label(card, text="waiting", font=("Segoe UI", 13), background="white")
        name.pack()
        return card, icon, name

    def set_card(self, widgets, choice, color):
        card, icon, name = widgets
        card.config(highlightbackground=color)
        icon.config(text=ICONS[choice], foreground=color)
        name.config(text=choice.title())

    def show_totals(self):
        g = self.game
        self.totals.config(text=f"You {g.wins}  -  {g.losses} Computer     Draws: {g.draws}")

    def choose(self, choice):
        if self.game.outcome:
            return
        computer, result = self.game.play(choice)
        mine, theirs = {"win": (GREEN, RED), "loss": (RED, GREEN), "draw": (ORANGE, ORANGE)}[result]
        self.set_card(self.you, choice, mine)
        self.set_card(self.computer, computer, theirs)
        text = {"win": "You win this round!", "loss": "Computer wins this round", "draw": "Draw"}[result]
        self.banner.config(text=text, background=mine)
        chip = self.chips[self.game.rounds - 1]
        short = {"win": "WIN", "loss": "LOSS", "draw": "DRAW"}[result]
        chip.config(text=f"Round {self.game.rounds}\n{short}", background=mine, foreground="white")
        self.show_totals()
        if self.check_over():
            final, color = {"win": ("YOU WIN THE MATCH!", GREEN), "loss": ("COMPUTER WINS THE MATCH", RED),
                            "draw": ("THE MATCH IS A DRAW", ORANGE)}[self.game.outcome]
            self.banner.config(text=final, background=color)
            for button in self.buttons:
                button.config(state="disabled")
