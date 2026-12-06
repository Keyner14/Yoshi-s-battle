# Arquitectura

El paquete `game` usa la biblioteca estándar y exporta una API común para
`ai`, `ui` y la demostración en `main.py`. Las pruebas de `tests/` pueden
ejecutarse sin inicializar Pygame.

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

La estructura conserva todos los directorios y módulos propuestos. Los
directorios de recursos vacíos incluyen `.gitkeep`. Los módulos de `ai` y
`ui` contienen documentación de sus responsabilidades para la siguiente fase.
