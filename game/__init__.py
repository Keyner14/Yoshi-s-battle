"""Public API for the game engine."""

from .board import BOARD_SIZE, Board, Coin, Position
from .game_engine import InvalidMoveError, apply_move, get_scores, get_winner, initialize_game
from .game_state import GameState
from .player import Player, PlayerType
from .rules import get_valid_moves, has_coins, is_game_over

__all__ = [
    "BOARD_SIZE",
    "Board",
    "Coin",
    "Position",
    "GameState",
    "Player",
    "PlayerType",
    "InvalidMoveError",
    "initialize_game",
    "get_valid_moves",
    "apply_move",
    "has_coins",
    "is_game_over",
    "get_scores",
    "get_winner",
]
