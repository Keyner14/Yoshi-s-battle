"""Legal knight moves and the end-of-game condition."""

from .board import Position, is_in_bounds
from .game_state import GameState
from .player import PlayerType

KNIGHT_MOVES = (
    (-2, -1),
    (-2, 1),
    (-1, -2),
    (-1, 2),
    (1, -2),
    (1, 2),
    (2, -1),
    (2, 1),
)


def has_coins(state: GameState) -> bool:
    return bool(state.board.coins)


def is_game_over(state: GameState) -> bool:
    return not has_coins(state)


def get_valid_moves(state: GameState, player: PlayerType) -> list[Position]:
    """List legal destinations for either player without advancing the turn."""
    if is_game_over(state):
        return []

    row, column = state.get_player(player).position
    occupied = state.get_player(player.opponent).position
    destinations = [(row + dr, column + dc) for dr, dc in KNIGHT_MOVES]
    return [
        position
        for position in destinations
        if is_in_bounds(position) and position != occupied
    ]
