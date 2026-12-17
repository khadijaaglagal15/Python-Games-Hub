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
