"""Game initialization, transitions and scores."""

from dataclasses import replace
from random import Random

from .board import Board, Position, all_positions
from .game_state import GameState
from .player import Player, PlayerType
from .rules import get_valid_moves, is_game_over


class InvalidMoveError(ValueError):
    """Raised when the current player cannot make the requested move."""


def initialize_game(seed: int | None = None) -> GameState:
    random = Random(seed)
    board = Board.generate(random)
    free_positions = [position for position in all_positions() if position not in board.coins]
    machine_position, human_position = random.sample(free_positions, 2)
    return GameState(
        board=board,
        machine=Player(PlayerType.MACHINE, machine_position),
        human=Player(PlayerType.HUMAN, human_position),
        turn=PlayerType.MACHINE,
    )


def apply_move(state: GameState, destination: Position) -> GameState:
    if is_game_over(state):
        raise InvalidMoveError("The game is already over.")
    if (
        not isinstance(destination, tuple)
        or len(destination) != 2
        or type(destination[0]) is not int
        or type(destination[1]) is not int
    ):
        raise InvalidMoveError(f"Expected a tuple of two integers, got {destination!r}")
    if destination not in get_valid_moves(state, state.turn):
        raise InvalidMoveError(f"Invalid destination: {destination!r}")

    player = state.get_player(state.turn)
    board, points = state.board.collect_coin(destination)
    moved_player = replace(player, position=destination, score=player.score + points)
    if state.turn is PlayerType.MACHINE:
        return GameState(board, moved_player, state.human, PlayerType.HUMAN)
    return GameState(board, state.machine, moved_player, PlayerType.MACHINE)


def get_scores(state: GameState) -> dict[PlayerType, int]:
    return {PlayerType.MACHINE: state.machine.score, PlayerType.HUMAN: state.human.score}


def get_winner(state: GameState) -> PlayerType | None:
    if not is_game_over(state) or state.machine.score == state.human.score:
        return None
    if state.machine.score > state.human.score:
        return PlayerType.MACHINE
    return PlayerType.HUMAN
