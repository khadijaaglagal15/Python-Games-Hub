"""Coordinates the player, the current game and score saving."""

import uuid


class GameManager:
    METRICS = ("attempts", "moves", "rounds", "difficulty")

    def __init__(self, player, score_manager=None):
        self.player = player
        self.score_manager = score_manager  # provided in Phase 6
        self.current_game = None
        self._games = {}

    def register(self, key, game_class):
        self._games[key] = game_class

    def available_games(self):
        return list(self._games)

    def start(self, key):
        """Create and start a game. An unfinished game is simply dropped."""
        if key not in self._games:
            raise KeyError(f"Unknown game: {key}")
        self.current_game = self._games[key]()
        self.current_game.start_game()
        return self.current_game

    def finish(self, result):
        """End the current game, save one record and return it."""
        if self.current_game is None:
            raise RuntimeError("No game in progress.")
        game = self.current_game
        game.end_game(result)
        record = {
            "game_id": uuid.uuid4().hex,
            "player_name": self.player.name,
            "game": game.name,
            "played_at": game.end_time.isoformat(timespec="seconds"),
            "score": game.score,
            "result": game.result,
            "duration_seconds": game.duration_seconds(),
        }
        metrics = game.metrics()
        for column in self.METRICS:
            record[column] = metrics.get(column, "")
        if self.score_manager is not None:
            self.score_manager.save_session(record)
        self.current_game = None
        return record
