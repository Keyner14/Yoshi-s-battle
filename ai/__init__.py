"""AI package implementing depth-limited Minimax with alpha-beta pruning."""

from .difficulty import Difficulty, get_depth_for_difficulty
from .heuristic import evaluate_state
from .minimax import get_best_move

__all__ = [
    "Difficulty",
    "get_depth_for_difficulty",
    "evaluate_state",
    "get_best_move",
]
