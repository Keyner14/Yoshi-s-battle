# Yoshi's Battle

Proyecto académico de Inteligencia Artificial de la Universidad del Valle.
Dos jugadores compiten por monedas en un tablero de 8 × 8 con movimientos de
caballo de ajedrez. La máquina controla al Yoshi verde y comienza la partida.
El usuario controla al Yoshi rojo. Gana quien tenga más puntos cuando se agoten
las monedas.

## Requisitos

- Python 3.11 o superior. Para instalar Pygame, usa Python 3.12 si tu versión
  o plataforma carece de un paquete precompilado.
- Git, pip y el módulo `venv`.

## Instalación

Si todavía no tienes el repositorio, clónalo y entra en su carpeta.

```bash
git clone https://github.com/Keyner14/Yoshi-s-battle.git
cd Yoshi-s-battle
```

Desde la raíz del proyecto, crea y activa un entorno con Python 3.12.
En Windows PowerShell usa estos comandos.

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

En Linux o macOS usa estos comandos.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Instala las dependencias desde el entorno activado.

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Ejecución

Con el entorno activado, ejecuta este comando desde la carpeta que contiene
`main.py`.

```bash
python main.py
```

Elige la dificultad y pulsa **Jugar**. La máquina verde abre la partida.
Controlas al Yoshi rojo. Haz clic en una casilla marcada para saltar, o usa
las flechas o Tab para recorrer los destinos y Enter para confirmar. Puedes
volver al menú con Escape y jugar otra partida desde la pantalla de resultados.

## Pruebas

```bash
python -m pytest -v
```

## Arquitectura y distribución del trabajo

| Ruta | Responsabilidad |
| --- | --- |
| `game/` | Integrante 1. Tablero, jugadores, estados, reglas y API del motor. |
| `ai/` | Integrante 2. Minimax, evaluación heurística y dificultades de profundidad 2, 4 y 6. |
| `ui/`, `assets/` | Integrante 3. Interfaz Pygame, recursos e integración de IA y motor. |
| `main.py` | Entrada a la interfaz de Pygame. |
| `tests/`, `docs/` | Pruebas del motor y documentación del proyecto. |

Consulta la [arquitectura](docs/architecture.md) y el
[contrato público del motor](docs/game_engine_api.md) antes de integrar los módulos.

## Flujo de trabajo con Git

Una vez que se publique el primer commit en `main`, esa rama será la base
compartida y estable. El motor se prepara en `feature/game-engine`. Los
integrantes 2 y 3 deberán crear `feature/minimax` y `feature/gui` a partir de
`main`, respectivamente.

Desde un clon con `main` ya publicado, actualiza la rama estable y crea tu
rama. Este ejemplo corresponde al integrante 2.

```bash
git switch main
git pull --ff-only origin main
git switch -c feature/minimax
```

Si tu rama ya existe, usa `git switch feature/minimax`. Revisa los cambios
con `git status`, ejecuta las pruebas y prepara un commit de tu módulo. Una vez
coordinada la publicación con el equipo, usa `git push -u origin feature/minimax`.
Cada integrante trabaja en su módulo y acuerda con el equipo los cambios a
los contratos compartidos antes de implementarlos.

## Estado actual

El motor, Minimax y la interfaz de Pygame están integrados. El informe
académico que explica la heurística está pendiente.
