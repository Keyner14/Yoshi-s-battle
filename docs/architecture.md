# Arquitectura

El paquete `game` usa la biblioteca estándar y exporta una API común para
`ai` y `ui`. `main.py` inicia la interfaz de Pygame mediante `ui.app.run`.
Las pruebas del motor y de la IA se ejecutan sin inicializar Pygame.

| Módulo | Responsabilidad |
| --- | --- |
| `game.board` | Coordenadas, valores, distribución y recolección de monedas. |
| `game.player` | Identificadores y datos de cada Yoshi. |
| `game.game_state` | Estado completo para un turno. |
| `game.rules` | Movimientos de caballo, ocupación y condición de finalización. |
| `game.game_engine` | Inicialización, transiciones de turno, puntuaciones y ganador. |
| `game.__init__` | Exportaciones públicas del motor. |

`GameState`, `Player` y `Board` son dataclasses congeladas. El tablero copia
el mapa de monedas recibido y expone esa copia como un mapa de solo lectura.
Cada movimiento devuelve un estado nuevo y puede compartir objetos inmutables
con el padre. Eso permite explorar varias ramas desde la misma posición. Las
puntuaciones viven en los jugadores y las monedas en el tablero.

Una semilla opcional controla un generador aleatorio local durante la
inicialización. El muestreo sin reemplazo asigna primero las monedas normales y
luego las dos posiciones de inicio. Las transiciones posteriores son deterministas.

`ai` implementa Minimax con profundidad limitada y poda alfa-beta. Usa el
motor para generar sucesores y evalúa los estados desde la perspectiva de la
máquina. Los niveles de dificultad fijan profundidades de 2, 4 y 6.

`ui` gestiona la selección de dificultad, la partida y el resultado. Traduce
las acciones del jugador a movimientos del motor y ejecuta la búsqueda de la
máquina en un hilo de trabajo. Carga los sprites desde `assets/images/`.
