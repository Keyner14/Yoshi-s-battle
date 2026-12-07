"""Tests for AI difficulty levels, heuristic evaluation, and alpha-beta Minimax."""

from math import inf
import random
import time

import pytest

from ai import Difficulty, evaluate_state, get_best_move, get_depth_for_difficulty
from ai.heuristic import _distance
from ai.minimax import _alphabeta
from game import (
    Board,
    Coin,
    GameState,
    Player,
    PlayerType,
    apply_move,
    get_valid_moves,
    initialize_game,
    is_game_over,
)


def _unpruned_minimax(state: GameState, depth: int, maximizing: bool) -> float:
    """Reference Minimax without alpha-beta pruning for equivalence testing."""
    if is_game_over(state):
        base = evaluate_state(state)
        if base > 0:
            return base + depth
        if base < 0:
            return base - depth
        return 0.0
    if depth == 0:
        return evaluate_state(state)

    moves = get_valid_moves(state, state.turn)
    if maximizing:
        return max(
            _unpruned_minimax(apply_move(state, move), depth - 1, False)
            for move in moves
        )
    return min(
        _unpruned_minimax(apply_move(state, move), depth - 1, True)
        for move in moves
    )


def test_difficulty_depths() -> None:
    assert Difficulty.BEGINNER == 2
    assert Difficulty.INTERMEDIATE == 4
    assert Difficulty.EXPERT == 6
    assert get_depth_for_difficulty(Difficulty.BEGINNER) == 2
    assert get_depth_for_difficulty("principiante") == 2
    assert get_depth_for_difficulty("intermediate") == 4
    assert get_depth_for_difficulty("experto") == 6
    with pytest.raises(ValueError):
        get_depth_for_difficulty("impossible")


def test_heuristic_terminal_states() -> None:
    empty_board = Board({})
    win_state = GameState(
        board=empty_board,
        machine=Player(PlayerType.MACHINE, (0, 0), score=12),
        human=Player(PlayerType.HUMAN, (7, 7), score=9),
        turn=PlayerType.MACHINE,
    )
    loss_state = GameState(
        board=empty_board,
        machine=Player(PlayerType.MACHINE, (0, 0), score=8),
        human=Player(PlayerType.HUMAN, (7, 7), score=13),
        turn=PlayerType.HUMAN,
    )
    tie_state = GameState(
        board=empty_board,
        machine=Player(PlayerType.MACHINE, (0, 0), score=5),
        human=Player(PlayerType.HUMAN, (7, 7), score=5),
        turn=PlayerType.MACHINE,
    )

    assert evaluate_state(win_state) > 1000.0
    assert evaluate_state(loss_state) < -1000.0
    assert evaluate_state(tie_state) == 0.0


def test_heuristic_considers_score_value_distance_and_race() -> None:
    # Higher score is better when board is identical.
    board = Board({(3, 3): Coin.SPECIAL})
    lower_score = GameState(
        board=board,
        machine=Player(PlayerType.MACHINE, (1, 2), score=1),
        human=Player(PlayerType.HUMAN, (7, 7), score=0),
        turn=PlayerType.MACHINE,
    )
    higher_score = GameState(
        board=board,
        machine=Player(PlayerType.MACHINE, (1, 2), score=4),
        human=Player(PlayerType.HUMAN, (7, 7), score=0),
        turn=PlayerType.MACHINE,
    )
    assert evaluate_state(higher_score) > evaluate_state(lower_score)

    # Special coin (3 pts) at distance 1 is valued higher than normal coin (1 pt) at distance 1.
    near_special = GameState(
        board=Board({(3, 3): Coin.SPECIAL}),
        machine=Player(PlayerType.MACHINE, (1, 2), score=0),
        human=Player(PlayerType.HUMAN, (7, 7), score=0),
        turn=PlayerType.MACHINE,
    )
    near_normal = GameState(
        board=Board({(3, 3): Coin.NORMAL}),
        machine=Player(PlayerType.MACHINE, (1, 2), score=0),
        human=Player(PlayerType.HUMAN, (7, 7), score=0),
        turn=PlayerType.MACHINE,
    )
    assert evaluate_state(near_special) > evaluate_state(near_normal)

    # Closer to the coin and having the turn to reach it first gives higher value.
    machine_first = GameState(
        board=Board({(3, 3): Coin.SPECIAL}),
        machine=Player(PlayerType.MACHINE, (1, 2), score=0),
        human=Player(PlayerType.HUMAN, (5, 4), score=0),
        turn=PlayerType.MACHINE,
    )
    human_first = GameState(
        board=Board({(3, 3): Coin.SPECIAL}),
        machine=Player(PlayerType.MACHINE, (1, 2), score=0),
        human=Player(PlayerType.HUMAN, (5, 4), score=0),
        turn=PlayerType.HUMAN,
    )
    assert evaluate_state(machine_first) > evaluate_state(human_first)


def test_heuristic_prefers_collecting_coin_over_hovering() -> None:
    state = GameState(
        board=Board({(3, 3): Coin.SPECIAL}),
        machine=Player(PlayerType.MACHINE, (1, 2), score=0),
        human=Player(PlayerType.HUMAN, (7, 7), score=0),
        turn=PlayerType.MACHINE,
    )
    collected = apply_move(state, (3, 3))
    hovered = apply_move(state, (2, 0))
    assert evaluate_state(collected) > evaluate_state(hovered)


def test_alphabeta_matches_unpruned_minimax() -> None:
    for seed in (1, 7, 42):
        state = initialize_game(seed=seed)
        ab_val = _alphabeta(state, depth=3, alpha=-inf, beta=inf, maximizing=True)
        mm_val = _unpruned_minimax(state, depth=3, maximizing=True)
        assert ab_val == pytest.approx(mm_val)


def test_get_best_move_validation() -> None:
    state = initialize_game(seed=42)
    for bad_depth in (0, -2, True, 2.5):
        with pytest.raises(ValueError):
            get_best_move(state, bad_depth)  # type: ignore[arg-type]

    finished = GameState(
        board=Board({}),
        machine=Player(PlayerType.MACHINE, (0, 0), score=10),
        human=Player(PlayerType.HUMAN, (7, 7), score=11),
        turn=PlayerType.MACHINE,
    )
    with pytest.raises(ValueError):
        get_best_move(finished, Difficulty.BEGINNER)


def test_get_best_move_prefers_higher_value_immediate_capture() -> None:
    state = GameState(
        board=Board({(3, 3): Coin.SPECIAL, (2, 0): Coin.NORMAL}),
        machine=Player(PlayerType.MACHINE, (1, 2), score=0),
        human=Player(PlayerType.HUMAN, (7, 7), score=0),
        turn=PlayerType.MACHINE,
    )
    for depth in (Difficulty.BEGINNER, Difficulty.INTERMEDIATE, Difficulty.EXPERT):
        move = get_best_move(state, depth)
        assert move == (3, 3)


@pytest.mark.parametrize(
    "difficulty",
    [Difficulty.BEGINNER, Difficulty.INTERMEDIATE, Difficulty.EXPERT],
)
def test_ai_completes_full_game_across_all_difficulties(difficulty: Difficulty) -> None:
    rng = random.Random(123)
    state = initialize_game(seed=10)
    turns = 0

    while not is_game_over(state):
        if state.turn is PlayerType.MACHINE:
            move = get_best_move(state, difficulty)
        else:
            move = rng.choice(get_valid_moves(state, PlayerType.HUMAN))
        assert move in get_valid_moves(state, state.turn)
        state = apply_move(state, move)
        turns += 1
        assert turns < 200

    assert is_game_over(state)
    assert state.machine.score + state.human.score == 21
    assert state.machine.score > state.human.score


def test_expert_beats_or_matches_beginner_against_greedy_human() -> None:
    def play_against_greedy(difficulty: Difficulty, seed: int) -> int:
        state = initialize_game(seed=seed)
        while not is_game_over(state):
            if state.turn is PlayerType.MACHINE:
                move = get_best_move(state, difficulty)
            else:
                # Greedy human: take highest-value coin in 1 move, else move closest to any coin.
                legal = get_valid_moves(state, PlayerType.HUMAN)
                move = max(
                    legal,
                    key=lambda pos: (
                        int(state.board.coin_at(pos) or 0),
                        -min(_distance(pos, c) for c in state.board.coins),
                    ),
                )
            state = apply_move(state, move)
        return state.machine.score - state.human.score

    beginner_total_margin = sum(play_against_greedy(Difficulty.BEGINNER, s) for s in range(5))
    expert_total_margin = sum(play_against_greedy(Difficulty.EXPERT, s) for s in range(5))
    assert expert_total_margin >= beginner_total_margin


def test_expert_depth_6_performance() -> None:
    state = initialize_game(seed=42)
    start = time.perf_counter()
    move = get_best_move(state, Difficulty.EXPERT)
    elapsed = time.perf_counter() - start
    assert move in get_valid_moves(state, PlayerType.MACHINE)
    assert elapsed < 2.0
