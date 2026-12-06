"""Player identifiers and data."""

from dataclasses import dataclass
from enum import Enum

from .board import Position


class PlayerType(Enum):
    MACHINE = "machine"
    HUMAN = "human"

    @property
    def opponent(self) -> "PlayerType":
        if self is PlayerType.MACHINE:
            return PlayerType.HUMAN
        return PlayerType.MACHINE


@dataclass(frozen=True)
class Player:
    player_type: PlayerType
    position: Position
    score: int = 0
