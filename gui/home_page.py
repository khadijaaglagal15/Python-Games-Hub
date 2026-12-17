"""Welcome screen and home page."""

from tkinter import ttk


class WelcomePage(ttk.Frame):
    def __init__(self, app):
        super().__init__(app)
        ttk.Label(self, text="Welcome to Python Games Hub", style="Title.TLabel").pack(pady=(100, 20))
        ttk.Label(self, text="Enter your name:").pack()
        entry = ttk.Entry(self, font=("Segoe UI", 12))
        entry.pack(pady=8)
        entry.focus()
        error = ttk.Label(self, foreground="red")

        def submit(event=None):
            try:
                app.set_player(entry.get())
            except (ValueError, OSError) as problem:
                error.config(text=str(problem))

        entry.bind("<Return>", submit)
        ttk.Button(self, text="Start", command=submit).pack(pady=8)
        error.pack()


class HomePage(ttk.Frame):
    def __init__(self, app):
        super().__init__(app)
        name = app.manager.player.name
        ttk.Label(self, text=f"Hello, {name}!", style="Title.TLabel").pack(pady=(100, 10))
        ttk.Label(self, text="Four mini-games, one local player.").pack()
        from gui.games_page import GamesPage
        ttk.Button(self, text="Choose a game", command=lambda: app.show(GamesPage)).pack(pady=20)
        ttk.Button(self, text="Change name", command=lambda: app.show(WelcomePage)).pack()
