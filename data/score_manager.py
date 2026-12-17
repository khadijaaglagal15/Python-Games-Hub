"""CSV history: one row per finished game."""

import csv
import shutil
from pathlib import Path

COLUMNS = ["game_id", "player_name", "game", "played_at", "score", "result",
           "duration_seconds", "attempts", "moves", "rounds", "difficulty"]


class ScoreManager:
    def __init__(self, path):
        self.path = Path(path)
        self.error = ""  # message of the last failed save

    def _header_ok(self):
        try:
            with open(self.path, newline="", encoding="utf-8") as file:
                return next(csv.reader(file), None) == COLUMNS
        except (OSError, UnicodeDecodeError, csv.Error):
            return False

    def _prepare(self):
        """Create the file. A damaged file is backed up first."""
        if self.path.exists():
            if self._header_ok():
                return
            shutil.copy(self.path, self.path.with_suffix(".csv.bak"))
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, COLUMNS).writeheader()

    def save_session(self, record):
        """Append one game. Return False if the file cannot be written."""
        try:
            self._prepare()
            with open(self.path, "a", newline="", encoding="utf-8") as file:
                csv.DictWriter(file, COLUMNS).writerow(record)
        except OSError as problem:
            self.error = str(problem)
            return False
        self.error = ""
        return True

    def load(self):
        """Return the valid rows. Damaged rows are skipped."""
        records = []
        if not self._header_ok():
            return records
        try:
            with open(self.path, newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    try:
                        row["score"] = int(row["score"])
                        row["duration_seconds"] = float(row["duration_seconds"])
                    except (TypeError, ValueError):
                        continue
                    if row["game"] and row["result"]:
                        records.append(row)
        except (OSError, UnicodeDecodeError, csv.Error):
            pass
        return records
