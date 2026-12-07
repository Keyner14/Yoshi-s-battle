"""Depth-limited Minimax search with alpha-beta pruning."""

from math import inf

from game import GameState, PlayerType, Position, apply_move, get_valid_moves, is_game_over

from .heuristic import evaluate_state


def _order_moves(state: GameState, moves: list[Position]) -> list[Position]:
    """Order moves to improve alpha-beta pruning by trying coin captures first."""
    coins = state.board.coins
    if not coins:
        return moves
    return sorted(moves, key=lambda pos: int(coins[pos]) if pos in coins else 0, reverse=True)


def _alphabeta(
    state: GameState,
    depth: int,
    alpha: float,
    beta: float,
    maximizing: bool,
) -> float:
    """Run depth-limited Minimax with alpha-beta pruning from the machine's perspective."""
    if is_game_over(state):
        base = evaluate_state(state)
        # Prefer faster wins and slower losses by adding a small depth bonus/penalty.
        if base > 0:
            return base + depth
        if base < 0:
            return base - depth
        return 0.0

    if depth == 0:
        return evaluate_state(state)

    moves = _order_moves(state, get_valid_moves(state, state.turn))
    if not moves:
        return evaluate_state(state)

    if maximizing:
        value = -inf
        for move in moves:
            child = apply_move(state, move)
            child_value = _alphabeta(child, depth - 1, alpha, beta, False)
            if child_value > value:
                value = child_value
            if value > alpha:
                alpha = value
            if alpha >= beta:
                break
        return value

    value = inf
    for move in moves:
        child = apply_move(state, move)
        child_value = _alphabeta(child, depth - 1, alpha, beta, True)
        if child_value < value:
            value = child_value
        if value < beta:
            beta = value
        if alpha >= beta:
            break
    return value


def get_best_move(state: GameState, depth: int) -> Position:
    """Return the best legal destination for the current player using alpha-beta Minimax."""
    if type(depth) is not int and not isinstance(depth, int) or isinstance(depth, bool) or depth <= 0:
        raise ValueError(f"Depth must be a positive integer, got {depth!r}")
    if is_game_over(state):
        raise ValueError("Cannot choose a move when the game is already over.")

    moves = _order_moves(state, get_valid_moves(state, state.turn))
    if not moves:
        raise ValueError("No valid moves available for the current player.")

    maximizing = state.turn is PlayerType.MACHINE
    best_move = moves[0]

    if maximizing:
        best_value = -inf
        alpha = -inf
        beta = inf
        for move in moves:
            child = apply_move(state, move)
            value = _alphabeta(child, depth - 1, alpha, beta, False)
            if value > best_value:
                best_value = value
                best_move = move
            if best_value > alpha:
                alpha = best_value
        return best_move

    best_value = inf
    alpha = -inf
    beta = inf
    for move in moves:
        child = apply_move(state, move)
        value = _alphabeta(child, depth - 1, alpha, beta, True)
        if value < best_value:
            best_value = value
            best_move = move
        if best_value < beta:
            beta = best_value
    return best_move
