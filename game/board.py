"""Board coordinates and immutable coin storage."""

from collections.abc import Mapping
from dataclasses import dataclass
from enum import IntEnum
from random import Random
from types import MappingProxyType

Position = tuple[int, int]
BOARD_SIZE = 8
SPECIAL_POSITIONS = frozenset({(3, 3), (3, 4), (4, 3), (4, 4)})
NORMAL_COIN_COUNT = 9


class Coin(IntEnum):
    NORMAL = 1
    SPECIAL = 3


def is_in_bounds(position: Position) -> bool:
    row, column = position
    return 0 <= row < BOARD_SIZE and 0 <= column < BOARD_SIZE


def all_positions() -> list[Position]:
    return [(row, column) for row in range(BOARD_SIZE) for column in range(BOARD_SIZE)]


@dataclass(frozen=True)
class Board:
    coins: Mapping[Position, Coin]

    def __post_init__(self) -> None:
        object.__setattr__(self, "coins", MappingProxyType(dict(self.coins)))

    @classmethod
    def generate(cls, random: Random) -> "Board":
        coins = dict.fromkeys(SPECIAL_POSITIONS, Coin.SPECIAL)
        available = [position for position in all_positions() if position not in coins]
        coins.update(dict.fromkeys(random.sample(available, NORMAL_COIN_COUNT), Coin.NORMAL))
        return cls(coins)

    def coin_at(self, position: Position) -> Coin | None:
        return self.coins.get(position)

    def collect_coin(self, position: Position) -> tuple["Board", int]:
        """Return the resulting board and the points collected."""
        coin = self.coin_at(position)
        if coin is None:
            return self, 0
        remaining = dict(self.coins)
        del remaining[position]
        return Board(remaining), int(coin)
