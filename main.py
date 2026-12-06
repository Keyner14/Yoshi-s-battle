"""Show an initial game state in the terminal."""

from game import get_scores, get_valid_moves, initialize_game


def main() -> None:
    state = initialize_game()
    scores = get_scores(state)
    print("Yoshi's Battle | Demostración del motor")
    print("Turno: máquina (verde)")
    print(f"Yoshi verde: {state.machine.position} | {scores[state.machine.player_type]} puntos")
    print(f"Yoshi rojo: {state.human.position} | {scores[state.human.player_type]} puntos")
    coins = {position: int(coin) for position, coin in sorted(state.board.coins.items())}
    print(f"Monedas (posición y valor): {coins}")
    print(f"Movimientos válidos del verde: {get_valid_moves(state, state.turn)}")


if __name__ == "__main__":
    main()
