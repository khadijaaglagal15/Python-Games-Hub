"""Load and save the local player profile (JSON)."""

import json

from core.player import Player


def load_player(path):
    """Return the saved Player, or None if missing or invalid."""
    try:
        with open(path, encoding="utf-8") as file:
            return Player.from_dict(json.load(file))
    except (OSError, ValueError):
        return None


def save_player(path, player):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(player.to_dict(), file, ensure_ascii=False)
