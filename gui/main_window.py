"""Main window: navigation between pages."""

import tkinter as tk
from pathlib import Path
from tkinter import ttk

import config
from core.game_manager import GameManager
from core.player import Player
from data.profile_store import load_player, save_player
from data.score_manager import ScoreManager
from games.guess_number import GuessNumber
from games.rock_paper_scissors import RockPaperScissors
from games.snake import Snake
from games.tic_tac_toe import TicTacToe
from gui.game_views.guess_view import GuessView
from gui.game_views.rps_view import RpsView
from gui.game_views.snake_view import SnakeView
from gui.game_views.xo_view import XoView
from gui.games_page import GamesPage
from gui.home_page import HomePage, WelcomePage
from gui.scoreboard_page import ScoreboardPage
from gui.statistics_page import StatisticsPage

GAMES = {"guess": (GuessNumber, GuessView), "rps": (RockPaperScissors, RpsView),
         "xo": (TicTacToe, XoView), "snake": (Snake, SnakeView)}


class MainWindow(tk.Tk):
    def __init__(self, data_dir=config.DATA_DIR):
        super().__init__()
        self.title("Python Games Hub")
        self.geometry("720x620")
        self.minsize(640, 600)
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(".", font=("Segoe UI", 11), background="#f4f6fb")
        style.configure("TButton", padding=8)
        style.configure("Title.TLabel", font=("Segoe UI", 20, "bold"), foreground="#283593")
        self.configure(background="#f4f6fb")
        self.profile_path = Path(data_dir) / config.PROFILE_FILE
        self.scores = ScoreManager(Path(data_dir) / config.SCORES_FILE)
        self.manager = None
        self.page = None
        self.nav = ttk.Frame(self, padding=8)
        for text, page in (("Home", HomePage), ("Games", GamesPage),
                           ("Scoreboard", ScoreboardPage), ("Statistics", StatisticsPage)):
            ttk.Button(self.nav, text=text, command=lambda p=page: self.show(p)).pack(side="left", padx=4)
        player = load_player(self.profile_path)
        if player:
            self.start_session(player)
        else:
            self.show(WelcomePage)

    def set_player(self, name):
        player = Player(name)  # raises ValueError if invalid
        save_player(self.profile_path, player)
        self.start_session(player)

    def start_session(self, player):
        if self.manager:
            self.manager.player = player
        else:
            self.manager = GameManager(player, self.scores)
            for key, (game_class, _) in GAMES.items():
                self.manager.register(key, game_class)
            if self.page:
                self.nav.pack(side="top", before=self.page)
            else:
                self.nav.pack(side="top")
        self.show(HomePage)

    def show(self, page_class, *args):
        if self.page:
            self.page.destroy()
        self.page = page_class(self, *args)
        self.page.pack(fill="both", expand=True, padx=20, pady=10)

    def open_game(self, key):
        self.show(GAMES[key][1])
