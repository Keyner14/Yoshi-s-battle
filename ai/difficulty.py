"""Difficulty levels and search depths for the Minimax AI."""

from enum import IntEnum


class Difficulty(IntEnum):
    """Supported AI difficulty levels mapped to Minimax search depths."""

    BEGINNER = 2
    INTERMEDIATE = 4
    EXPERT = 6


def get_depth_for_difficulty(difficulty: Difficulty | str) -> int:
    """Return the search depth corresponding to a difficulty level."""
    if isinstance(difficulty, Difficulty):
        return int(difficulty)
    if isinstance(difficulty, str):
        normalized = difficulty.strip().upper()
        aliases = {
            "BEGINNER": Difficulty.BEGINNER,
            "PRINCIPIANTE": Difficulty.BEGINNER,
            "INTERMEDIATE": Difficulty.INTERMEDIATE,
            "INTERMEDIO": Difficulty.INTERMEDIATE,
            "EXPERT": Difficulty.EXPERT,
            "EXPERTO": Difficulty.EXPERT,
        }
        if normalized in aliases:
            return int(aliases[normalized])
    raise ValueError(f"Unknown difficulty level: {difficulty!r}")
