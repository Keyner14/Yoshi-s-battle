"""Simple heuristic evaluation of game states for depth-limited Minimax."""

from game import GameState, PlayerType, Position, is_game_over

WIN_SCORE = 1000.0
SCORE_WEIGHT = 10.0
RACE_WEIGHT = 1.5


def _distance(a: Position, b: Position) -> int:
    """Estimate minimum knight moves between two board positions."""
    dr = abs(a[0] - b[0])
    dc = abs(a[1] - b[1])
    if dr == 0 and dc == 0:
        return 0
    if dr + dc == 1:
        return 3
    if dr == 1 and dc == 1:
        return 2
    if dr == 2 and dc == 2:
        return 4
    return max((dr + 1) // 2, (dc + 1) // 2, (dr + dc + 2) // 3)


def evaluate_state(state: GameState) -> float:
    """Evaluate a GameState from the machine's (MAX) perspective.

    Combines four factors:
    1. Score difference between machine and human.
    2. Distance from each player to each remaining coin.
    3. Value of each coin (normal = 1, special = 3).
    4. Which player is likely to reach each coin first.
    """
    score_diff = state.machine.score - state.human.score

    if is_game_over(state):
        if score_diff > 0:
            return WIN_SCORE + score_diff
        if score_diff < 0:
            return -WIN_SCORE + score_diff
        return 0.0

    total = SCORE_WEIGHT * score_diff
    machine_pos = state.machine.position
    human_pos = state.human.position
    machine_turn = state.turn is PlayerType.MACHINE

    for coin_pos, coin in state.board.coins.items():
        value = float(coin)
        d_machine = _distance(machine_pos, coin_pos)
        d_human = _distance(human_pos, coin_pos)

        # Closer, higher-value coins are worth more.
        total += value * ((1.0 / d_machine) - (1.0 / d_human))

        # Bonus for being closer to the coin (turn breaks ties).
        if d_machine < d_human or (d_machine == d_human and machine_turn):
            total += RACE_WEIGHT * value
        else:
            total -= RACE_WEIGHT * value

    return total
