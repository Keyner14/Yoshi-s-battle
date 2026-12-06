import pytest

from game import BOARD_SIZE, Board, Coin, PlayerType, get_scores, initialize_game
from game.board import all_positions, is_in_bounds


def test_board_dimensions():
    assert BOARD_SIZE == 8
    assert set(all_positions()) == {(row, col) for row in range(8) for col in range(8)}
    assert is_in_bounds((0, 0))
    assert is_in_bounds((7, 7))
    assert not is_in_bounds((-1, 0))
    assert not is_in_bounds((0, 8))


@pytest.mark.parametrize("seed", [0, 7, 42, -1])
def test_initial_layout(seed):
    state = initialize_game(seed)
    coins = state.board.coins

    assert {p for p, coin in coins.items() if coin == Coin.SPECIAL} == {
        (3, 3), (3, 4), (4, 3), (4, 4),
    }
    assert len(coins) == 13
    assert list(coins.values()).count(Coin.NORMAL) == 9
    assert sum(coins.values()) == 21
    assert all(is_in_bounds(position) for position in coins)
    assert state.machine.position != state.human.position
    for player in PlayerType:
        position = state.get_player(player).position
        assert is_in_bounds(position)
        assert position not in coins
    assert get_scores(state) == {PlayerType.MACHINE: 0, PlayerType.HUMAN: 0}
    assert state.turn is PlayerType.MACHINE


def test_seed_reproduces_game():
    assert initialize_game(17) == initialize_game(17)


def test_board_copies_and_protects_coin_mapping():
    coins = {(3, 3): Coin.SPECIAL}
    board = Board(coins)
    coins.clear()

    assert board.coin_at((3, 3)) is Coin.SPECIAL
    with pytest.raises(TypeError):
        board.coins[(3, 3)] = Coin.NORMAL
