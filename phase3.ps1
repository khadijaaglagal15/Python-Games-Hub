# phase3.ps1 - repairs the Phase 2 file names and adds the core classes.
# Run it from inside your Python_Games_Hub folder.
$ErrorActionPreference = 'Stop'
$root = (Get-Location).Path
if (-not (Test-Path -LiteralPath (Join-Path $root 'main.py')) -or -not (Test-Path -LiteralPath (Join-Path $root 'core'))) {
    Write-Host 'Run this script from the Python_Games_Hub folder.' -ForegroundColor Red
    exit 1
}
$utf8 = New-Object System.Text.UTF8Encoding($false)

# Writes a file only if it is missing or still a placeholder
function Save-File($Path, $Content) {
    $full = Join-Path $root $Path
    New-Item -ItemType Directory -Path (Split-Path $full) -Force | Out-Null
    if (Test-Path -LiteralPath $full) {
        $old = [IO.File]::ReadAllText($full)
        if ($old -notmatch 'implemented in a later phase') {
            Write-Host "Kept (already has content): $Path" -ForegroundColor Yellow
            return
        }
    }
    [IO.File]::WriteAllText($full, $Content.Replace("`r`n", "`n") + "`n", $utf8)
    Write-Host "Written: $Path"
}

Save-File 'core/player.py' @'
"""The single local player."""


class Player:
    """Represents the player. Statistics are computed from the CSV, not stored here."""

    MAX_NAME_LENGTH = 30

    def __init__(self, name):
        self.rename(name)

    def rename(self, name):
        """Change the name after validating it."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("The name cannot be empty.")
        name = name.strip()
        if len(name) > self.MAX_NAME_LENGTH:
            raise ValueError(f"The name is limited to {self.MAX_NAME_LENGTH} characters.")
        self.name = name

    def to_dict(self):
        return {"name": self.name}

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            raise ValueError("Invalid player profile.")
        return cls(data.get("name"))
'@

Save-File 'core/game.py' @'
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
'@

Save-File 'core/game_manager.py' @'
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
'@

Save-File 'tests/test_player.py' @'
import unittest

from core.game import Game
from core.game_manager import GameManager
from core.player import Player


class DummyGame(Game):
    name = "Dummy"

    def play(self, value=None):
        return value

    def calculate_score(self):
        return 10


class FakeScores:
    def __init__(self):
        self.saved = []

    def save_session(self, record):
        self.saved.append(record)


class CoreTests(unittest.TestCase):
    def setUp(self):
        self.scores = FakeScores()
        self.manager = GameManager(Player("Salma"), self.scores)
        self.manager.register("dummy", DummyGame)

    def test_player_name_is_cleaned(self):
        self.assertEqual(Player("  Salma ").name, "Salma")

    def test_invalid_names(self):
        for name in ("", "   ", None, "x" * 31):
            with self.assertRaises(ValueError):
                Player(name)

    def test_profile_round_trip(self):
        self.assertEqual(Player.from_dict(Player("Salma").to_dict()).name, "Salma")

    def test_finish_saves_one_record(self):
        self.manager.start("dummy")
        record = self.manager.finish("win")
        self.assertEqual(self.scores.saved, [record])
        self.assertEqual((record["score"], record["result"]), (10, "win"))
        self.assertEqual(record["attempts"], "")

    def test_cannot_finish_twice(self):
        self.manager.start("dummy")
        self.manager.finish("win")
        with self.assertRaises(RuntimeError):
            self.manager.finish("win")

    def test_unknown_game(self):
        with self.assertRaises(KeyError):
            self.manager.start("chess")


if __name__ == "__main__":
    unittest.main()
'@

Save-File 'games/guess_number.py' '"""guess_number: implemented in a later phase."""'

Save-File 'games/rock_paper_scissors.py' '"""rock_paper_scissors: implemented in a later phase."""'

Save-File 'games/tic_tac_toe.py' '"""tic_tac_toe: implemented in a later phase."""'

Save-File 'games/snake.py' '"""snake: implemented in a later phase."""'

Save-File 'gui/main_window.py' '"""main_window: implemented in a later phase."""'

Save-File 'gui/home_page.py' '"""home_page: implemented in a later phase."""'

Save-File 'gui/games_page.py' '"""games_page: implemented in a later phase."""'

Save-File 'gui/scoreboard_page.py' '"""scoreboard_page: implemented in a later phase."""'

Save-File 'gui/statistics_page.py' '"""statistics_page: implemented in a later phase."""'

Save-File 'gui/game_views/guess_view.py' '"""guess_view: implemented in a later phase."""'

Save-File 'gui/game_views/rps_view.py' '"""rps_view: implemented in a later phase."""'

Save-File 'gui/game_views/xo_view.py' '"""xo_view: implemented in a later phase."""'

Save-File 'gui/game_views/snake_view.py' '"""snake_view: implemented in a later phase."""'

Save-File 'analytics/data_analyzer.py' '"""data_analyzer: implemented in a later phase."""'

Save-File 'analytics/charts.py' '"""charts: implemented in a later phase."""'

Save-File 'tests/test_games.py' '"""test_games: implemented in a later phase."""'

Save-File 'tests/test_score_manager.py' '"""test_score_manager: implemented in a later phase."""'

Save-File 'tests/test_analytics.py' '"""test_analytics: implemented in a later phase."""'


# Empty folders kept in Git
foreach ($d in 'images', 'icons', 'sounds') {
    New-Item -ItemType File -Path (Join-Path $root "assets\$d\.gitkeep") -Force | Out-Null
}

# Remove ONLY the wrongly named items (the names contain { } )
Get-ChildItem -LiteralPath $root -Recurse -File -Filter '*{*}*.py' |
    Where-Object { $_.FullName -notmatch '\\\.venv\\' -and [IO.File]::ReadAllText($_.FullName) -match 'implemented in a later phase' } |
    ForEach-Object { Write-Host "Removed: $($_.Name)"; Remove-Item -LiteralPath $_.FullName }
$bad = Join-Path $root 'assets\{images,icons,sounds}'
if (Test-Path -LiteralPath $bad) {
    if (-not (Get-ChildItem -LiteralPath $bad -Force | Where-Object { $_.Name -ne '.gitkeep' })) {
        Remove-Item -LiteralPath $bad -Recurse -Force
        Write-Host 'Removed: wrongly named assets folder'
    }
}

Write-Host "`nRunning tests..." -ForegroundColor Cyan
$ErrorActionPreference = 'Continue'
& (Join-Path $root '.venv\Scripts\python.exe') -m unittest discover -s tests -t . -v
exit $LASTEXITCODE
