from dataclasses import replace

import pytest

from game import (
    Board,
    Coin,
    GameState,
    InvalidMoveError,
    Player,
    PlayerType,
    apply_move,
    get_scores,
    get_valid_moves,
    get_winner,
    has_coins,
    initialize_game,
    is_game_over,
)


@pytest.fixture
def state():
    return GameState(
        Board({(2, 1): Coin.NORMAL, (3, 3): Coin.SPECIAL}),
        Player(PlayerType.MACHINE, (1, 2), 8),
        Player(PlayerType.HUMAN, (0, 0), 9),
        PlayerType.MACHINE,
    )


@pytest.mark.parametrize("destination", [(-1, 1), (1, 3), (0, 0), (2, 1)])
def test_rejects_illegal_destinations(state, destination):
    before = replace(state, board=Board(state.board.coins))
    with pytest.raises(InvalidMoveError, match="Invalid destination"):
        apply_move(state, destination)

    assert state == before


@pytest.mark.parametrize(
    "destination",
    [
        pytest.param((3.0, 1.0), id="integral-floats"),
        pytest.param((3.5, 1), id="fractional-float"),
        pytest.param((3, True), id="boolean"),
        pytest.param(("3", "1"), id="strings"),
        pytest.param([3, 1], id="list"),
        pytest.param((3,), id="short-tuple"),
        pytest.param((3, 1, 0), id="long-tuple"),
        pytest.param(None, id="none"),
    ],
)
def test_rejects_malformed_destinations(state, destination):
    before = replace(state, board=Board(state.board.coins))
    assert (3, 1) in get_valid_moves(state, state.turn)

    with pytest.raises(InvalidMoveError, match="Expected a tuple of two integers"):
        apply_move(state, destination)

    assert state == before


def test_empty_destination_and_turns(state):
    after_machine = apply_move(state, (3, 1))
    assert after_machine.machine.position == (3, 1)
    assert after_machine.turn is PlayerType.HUMAN
    assert after_machine.board.coins == state.board.coins
    assert get_scores(after_machine) == get_scores(state)

    after_human = apply_move(after_machine, (2, 1))
    assert after_human.human.position == (2, 1)
    assert after_human.human.score == state.human.score + 1
    assert after_human.board.coin_at((2, 1)) is None
    assert after_human.turn is PlayerType.MACHINE


def test_special_coin_and_independent_successors(state):
    special = apply_move(state, (3, 3))
    empty = apply_move(state, (3, 1))
    apply_move(empty, (2, 1))

    assert special.machine.position == (3, 3)
    assert special.machine.score == 11
    assert special.human == empty.human == state.human
    assert special.turn is empty.turn is PlayerType.HUMAN
    assert special.board.coins == {(2, 1): Coin.NORMAL}
    assert empty.board.coins == state.board.coins == {
        (2, 1): Coin.NORMAL, (3, 3): Coin.SPECIAL,
    }
    assert empty.machine.score == state.machine.score == 8
    assert state.machine.position == (1, 2)
    assert state.turn is PlayerType.MACHINE


def test_coin_can_only_be_collected_once(state):
    current = state
    moves = [(3, 1), (2, 1), (1, 2), (0, 0), (3, 1), (2, 1)]
    for destination in moves:
        current = apply_move(current, destination)
        assert sum(current.board.coins.values()) + sum(get_scores(current).values()) == 21

    assert current.human.position == (2, 1)
    assert current.human.score == 10
    assert current.board.coins == {(3, 3): Coin.SPECIAL}


def test_final_coin_ends_game_and_disallows_moves(state):
    current = apply_move(state, (3, 3))
    assert has_coins(current)
    assert not is_game_over(current)
    assert get_winner(current) is None

    final = apply_move(current, (2, 1))
    assert not has_coins(final)
    assert is_game_over(final)
    assert get_winner(final) is PlayerType.MACHINE
    assert get_scores(final) == {PlayerType.MACHINE: 11, PlayerType.HUMAN: 10}
    assert get_valid_moves(final, PlayerType.MACHINE) == []
    with pytest.raises(InvalidMoveError, match="already over"):
        apply_move(final, (1, 2))


def test_human_collects_last_coin_and_wins():
    state = GameState(
        Board({(2, 1): Coin.NORMAL}),
        Player(PlayerType.MACHINE, (7, 7), 10),
        Player(PlayerType.HUMAN, (0, 0), 10),
        PlayerType.HUMAN,
    )
    assert not is_game_over(state)
    assert get_winner(state) is None

    final = apply_move(state, (2, 1))

    assert is_game_over(final)
    assert final.board.coin_at((2, 1)) is None
    assert get_scores(final) == {PlayerType.MACHINE: 10, PlayerType.HUMAN: 11}
    assert get_winner(final) is PlayerType.HUMAN
    assert state.board.coin_at((2, 1)) is Coin.NORMAL


def test_initialized_game_conserves_points_during_moves():
    state = initialize_game(42)
    for _ in range(30):
        if is_game_over(state):
            break
        state = apply_move(state, get_valid_moves(state, state.turn)[0])
        assert sum(state.board.coins.values()) + sum(get_scores(state).values()) == 21
