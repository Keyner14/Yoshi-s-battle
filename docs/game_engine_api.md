# API pública del motor

Importa los tipos y funciones desde `game`. Las coordenadas siempre se expresan
como `(row, column)`, con índices de 0 a 7.

## Tipos

| Tipo | Datos disponibles |
| --- | --- |
| `Position` | Tupla de exactamente dos elementos en orden fila, columna. Cada coordenada debe ser de tipo `int` y estar entre 0 y 7. |
| `PlayerType` | `MACHINE` controla el verde y `HUMAN` controla el rojo. `opponent` devuelve el otro identificador. |
| `Player` | Datos inmutables `player_type`, `position` y `score`. |
| `Coin` | Enumeración numérica con `NORMAL = 1` y `SPECIAL = 3`. |
| `Board` | `coins` es un mapa de solo lectura de `Position` a `Coin`. `coin_at(position)` devuelve una moneda o `None`. `collect_coin(position)` devuelve el tablero resultante y los puntos recolectados. |
| `GameState` | Estado inmutable con `board`, `machine`, `human` y `turn`. `get_player(player)` obtiene el jugador por su identificador. |

`BOARD_SIZE` vale 8. Usa `initialize_game` para crear estados iniciales
válidos y `apply_move` para obtener sus sucesores.

## Funciones

| Firma | Parámetros y resultado |
| --- | --- |
| `initialize_game(seed: int \| None = None) -> GameState` | Crea una partida nueva. La misma semilla reproduce la colocación inicial en el mismo entorno. |
| `get_valid_moves(state: GameState, player: PlayerType) -> list[Position]` | Devuelve los destinos legales de cualquiera de los dos jugadores. El resultado está vacío si la partida terminó. |
| `apply_move(state: GameState, destination: Position) -> GameState` | Mueve al jugador de `state.turn`, recoge la moneda que haya en el destino y cambia el turno. Devuelve un estado nuevo. |
| `has_coins(state: GameState) -> bool` | Indica si queda alguna moneda. |
| `is_game_over(state: GameState) -> bool` | Indica si se agotaron las monedas. |
| `get_scores(state: GameState) -> dict[PlayerType, int]` | Devuelve una copia de las puntuaciones indexada por jugador. |
| `get_winner(state: GameState) -> PlayerType \| None` | Devuelve el jugador con mayor puntuación al terminar. Devuelve `None` durante la partida o en un empate de un estado construido manualmente. |

`apply_move` lanza `InvalidMoveError` (subclase de `ValueError`) si el destino
tiene un formato inválido, está fuera del tablero, incumple el desplazamiento
de caballo, está ocupado por el adversario o se solicita después del final.
Los booleanos, decimales y cadenas se rechazan sin conversión. Cualquier
intento inválido conserva intacto el estado original. Pasa siempre un
`PlayerType` válido a `get_valid_moves` y `get_player`. `get_player` lanza
`ValueError` si recibe un identificador desconocido.

## Simulación para Minimax

La máquina abre la partida y los turnos alternan después de cada movimiento
válido. Genera cada sucesor a partir del mismo estado padre.

```python
from game import apply_move, get_valid_moves, initialize_game

state = initialize_game(seed=42)
successors = [
    apply_move(state, destination)
    for destination in get_valid_moves(state, state.turn)
]
```

`ai.get_best_move(state: GameState, depth: int) -> Position` elige un destino
legal para el jugador de `state.turn`. Requiere una profundidad entera positiva
y lanza `ValueError` si la partida terminó o el jugador no tiene movimientos
legales. La interfaz la llama en el turno de la máquina con una profundidad de
2, 4 o 6, según la dificultad.

## Consulta desde la interfaz gráfica

`get_valid_moves` sirve para consultar destinos sin avanzar el turno.
`ui.game_screen.board_position` traduce un clic en el tablero a una fila y una
columna enteras. `App.handle_human_turn` usa el destino y los movimientos
consultados para decidir si aplica el salto. El siguiente ejemplo ilustra
esa comprobación.

```python
from game import GameState, PlayerType, Position, apply_move, get_valid_moves

def handle_click(state: GameState, destination: Position) -> GameState:
    human_moves = get_valid_moves(state, PlayerType.HUMAN)
    if state.turn is PlayerType.HUMAN and destination in human_moves:
        return apply_move(state, destination)
    return state
```

La interfaz conserva el estado devuelto, usa `get_scores` para actualizar el
marcador y llama a `get_winner` al detectar el final con `is_game_over`.
