# Instrucciones del proyecto

Yoshi's Battle es un proyecto académico de Inteligencia Artificial de la
Universidad del Valle. Usa Python 3.11 o superior, pytest y Pygame para la
interfaz. Mantén el código modular, legible y fácil de explicar.

## Reglas

- Tablero de 8 × 8 con coordenadas `(row, column)` de 0 a 7.
- Cuatro monedas especiales de tres puntos en `(3, 3)`, `(3, 4)`, `(4, 3)`
  y `(4, 4)`. Nueve monedas normales de un punto en casillas aleatorias distintas.
- Los Yoshis se colocan aleatoriamente al inicio, en casillas distintas y libres
  de monedas. Ambos empiezan con cero puntos.
- La máquina juega con el verde y abre la partida. El humano juega con el rojo.
- Cada turno admite un movimiento de caballo dentro del tablero a una casilla
  libre del adversario. Las monedas son opcionales para el movimiento.
- Al recoger una moneda, retírala del tablero y suma su valor al jugador.
- Las puntuaciones están disponibles durante toda la partida. La partida termina
  al agotarse las monedas y gana el mayor puntaje. Los 21 puntos impiden el
  empate en una partida normal. Evita límites de turnos y otras condiciones.

## Arquitectura y alcance

- Integrante 1 mantiene `game/`, que contiene el tablero, los jugadores, el
  estado, las reglas y el motor. Sus dependencias son de la biblioteca estándar.
- Integrante 2 mantiene `ai/`, con Minimax, la heurística y las profundidades
  2, 4 y 6. La entrada pública de la IA es `get_best_move(state, depth) -> Position`.
- Integrante 3 mantiene `ui/`, `assets/` y la integración con Pygame.
- `main.py` inicia la interfaz de Pygame, `tests/` contiene pruebas y `docs/`
  describe la arquitectura y la API.
- Trabaja en el módulo asignado. Coordina los cambios fuera de ese alcance y
  los cambios a los contratos compartidos. Evita cambios innecesarios.

## Convenciones y contratos

Usa nombres en inglés y anotaciones de tipos. La documentación puede escribirse
en español. Mantén el motor independiente de `ai`, `ui` y Pygame. Ambas capas
consumen la API de `game`, documentada en [docs/game_engine_api.md](docs/game_engine_api.md).

La API expone `GameState`, `PlayerType`, `Position`, `initialize_game`,
`get_valid_moves`, `apply_move`, `has_coins`, `is_game_over`, `get_scores`
y `get_winner`. Consulta movimientos de cualquier jugador sin alterar el turno.
Aplica movimientos exclusivamente al jugador del turno y devuelve un estado
independiente. Rechaza movimientos ilegales con `InvalidMoveError`.

## Instalación y pruebas

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest -v
```

En PowerShell activa con `.venv\Scripts\Activate.ps1`. Ejecuta las pruebas
antes de dar una tarea por terminada y reporta cualquier impedimento real.

## Git

Inspecciona la rama y el estado antes de editar. Conserva el trabajo existente.
Usa `main` para la versión estable y las ramas `feature/game-engine`,
`feature/minimax` y `feature/gui` según el módulo. Coordina las integraciones
con el equipo y evita commits, merges y publicaciones sin autorización.
