"""Game selection page."""

from tkinter import ttk


class GamesPage(ttk.Frame):
    def __init__(self, app):
        super().__init__(app)
        ttk.Label(self, text="Choose a game", style="Title.TLabel").pack(pady=15)
        for key in app.manager.available_games():
            game = app.manager._games[key]
            ttk.Button(self, text=game.name, width=30,
                       command=lambda k=key: app.open_game(k)).pack(pady=(14, 2))
            ttk.Label(self, text=game.description).pack()
