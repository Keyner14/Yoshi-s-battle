import pytest

from game import Board, Coin, GameState, Player, PlayerType, get_valid_moves


@pytest.mark.parametrize(
    ("position", "expected"),
    [
        ((3, 3), {(1, 2), (1, 4), (2, 1), (2, 5), (4, 1), (4, 5), (5, 2), (5, 4)}),
        ((0, 0), {(1, 2), (2, 1)}),
        ((0, 3), {(1, 1), (1, 5), (2, 2), (2, 4)}),
    ],
)
def test_knight_destinations(position, expected):
    state = GameState(
        Board({(3, 4): Coin.SPECIAL}),
        Player(PlayerType.MACHINE, position),
        Player(PlayerType.HUMAN, (7, 7)),
        PlayerType.MACHINE,
    )

    assert set(get_valid_moves(state, PlayerType.MACHINE)) == expected


def test_query_either_player_without_changing_state():
    state = GameState(
        Board({(3, 4): Coin.SPECIAL}),
        Player(PlayerType.MACHINE, (1, 2)),
        Player(PlayerType.HUMAN, (0, 0)),
        PlayerType.MACHINE,
    )

    assert (0, 0) not in get_valid_moves(state, PlayerType.MACHINE)
    assert get_valid_moves(state, PlayerType.HUMAN) == [(2, 1)]
    assert state.turn is PlayerType.MACHINE
    assert state.human.position == (0, 0)
    assert state.machine.position == (1, 2)
    assert state.board.coins == {(3, 4): Coin.SPECIAL}
