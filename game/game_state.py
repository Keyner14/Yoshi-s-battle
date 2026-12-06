"""Snapshot of a game at the start of a turn."""

from dataclasses import dataclass

from .board import Board
from .player import Player, PlayerType


@dataclass(frozen=True)
class GameState:
    board: Board
    machine: Player
    human: Player
    turn: PlayerType

    def get_player(self, player: PlayerType) -> Player:
        if player is PlayerType.MACHINE:
            return self.machine
        if player is PlayerType.HUMAN:
            return self.human
        raise ValueError(f"Unknown player: {player!r}")
