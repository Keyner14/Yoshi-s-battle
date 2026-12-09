# Yoshi's Battle

**Universidad del Valle · Escuela de Ingeniería de Sistemas y Computación**

**Asignatura** Inteligencia Artificial

Proyecto académico en Python que combina un juego de tablero para dos
adversarios con una inteligencia artificial y una interfaz gráfica de escritorio.

**Integrantes** · Completar con los nombres completos antes de la entrega.

- [Nombre completo del integrante responsable del motor]
- [Nombre completo del integrante responsable de la inteligencia artificial]
- [Nombre completo del integrante responsable de la interfaz e integración]

## Descripción del juego

Recoge más puntos que tu adversario en un tablero de 8 × 8. La máquina
controla al Yoshi verde y siempre mueve primero. El jugador humano controla
al rojo. Ambos comienzan en casillas aleatorias distintas y libres de monedas.
En cada turno, el Yoshi activo salta como un caballo de ajedrez: dos casillas
en un eje y una en el otro. El destino debe estar dentro del tablero y libre
del adversario.

Hay nueve monedas normales distribuidas al azar, de un punto cada una, y
cuatro monedas especiales en el centro, de tres puntos cada una. Al caer
sobre una moneda, el jugador la recoge y su valor se suma al marcador. La
partida termina cuando se recogen las 13 monedas. Gana quien tenga más puntos.

## Inteligencia artificial

La máquina elige su movimiento mediante Minimax con profundidad limitada.
Al llegar al límite en un estado no terminal, la heurística considera la
diferencia de puntuaciones, el valor de las monedas restantes y la distancia
estimada en saltos de caballo de cada Yoshi a cada moneda. La carrera por cada
moneda favorece al jugador más cercano y usa el turno para desempatar
distancias. En los estados terminales, la evaluación se basa en el ganador
y la diferencia final de puntos.

La búsqueda usa poda alfa-beta y prueba primero los movimientos que recogen
monedas de mayor valor.

| Nivel | Profundidad de búsqueda |
| --- | ---: |
| Principiante | 2 |
| Intermedio | 4 |
| Experto | 6 |

## Requisitos del sistema

- Python 3.11 o superior. Se recomienda **Python 3.12**, versión usada para verificar la instalación.
- Git y una instalación de Python con `pip` y `venv`.
- Windows, Linux o macOS con una sesión de escritorio para abrir la ventana.
- Pygame 2.6.1 para la interfaz y Pytest 8.4 o posterior de la serie 8 para las pruebas. Ambos se instalan desde `requirements.txt`.

## Instalación y configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/Keyner14/Yoshi-s-battle.git
cd Yoshi-s-battle
```

La rama predeterminada `main` contiene el juego completo.

### 2. Crear el entorno virtual

En Windows PowerShell, usa el lanzador de Python:

```powershell
py -3.12 -m venv .venv
```

En Linux o macOS, usa:

```bash
python3 -m venv .venv
```

Si hay varias versiones instaladas, puedes seleccionar la recomendada con
`python3.12 -m venv .venv`. También puedes usar `python -m venv .venv` si
`python --version` muestra el intérprete compatible que quieres utilizar.

### 3. Activar el entorno virtual

En Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar las dependencias

Con el entorno activado, `python` apunta al intérprete de `.venv`.
Ejecuta desde la raíz del repositorio:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

## Ejecución del juego

Desde la carpeta que contiene `main.py`, con el entorno virtual activado:

```bash
python main.py
```

## Cómo jugar

1. En el menú, elige **Principiante**, **Intermedio** o **Experto** con el
   ratón, las flechas o Tab. Pulsa **Jugar** o confirma con Enter o Espacio.
2. Tras el salto del Yoshi verde, haz clic en una casilla resaltada para
   mover al rojo. También puedes recorrer los destinos con las flechas o
   Tab y confirmar con Enter o Espacio.
3. Las monedas doradas valen un punto y las rojas, tres. El marcador junto
   al tablero muestra ambos puntajes y cuántas monedas quedan.
4. La pantalla de resultados muestra el ganador y los puntajes finales.
   Selecciona **Volver a jugar** para otra partida o **Elegir dificultad**
   para regresar al menú.

Durante la partida puedes usar Escape o **Volver al menú**. Cierra la
ventana para salir del juego.

## Arquitectura del proyecto

```text
Yoshi-s-battle/
├── main.py           # Entrada a la aplicación gráfica
├── game/             # Tablero, jugadores, estado, reglas y transiciones
├── ai/               # Minimax, heurística y niveles de dificultad
├── ui/               # Controlador Pygame, menú, tablero y resultados
├── assets/images/    # Imágenes de los Yoshis y las monedas
├── tests/            # Pruebas del motor y de la IA
├── docs/             # Arquitectura y contrato del motor
└── requirements.txt
```

El motor usa la biblioteca estándar de Python. La IA y la interfaz
consumen su API pública. [API del motor](docs/game_engine_api.md)

## Pruebas automatizadas

```bash
python -m pytest -v
```

La suite comprueba la inicialización del tablero, los movimientos, la
recolección y los puntajes, la independencia de los estados y la
finalización. Las pruebas de IA cubren las dificultades, la heurística,
la equivalencia con Minimax sin poda y partidas simuladas.

## Solución de problemas frecuentes

| Problema | Qué comprobar |
| --- | --- |
| La terminal no reconoce Python | En Windows prueba `py -3.12 --version`. En Linux o macOS prueba `python3 --version`. Usa ese comando para crear el entorno y luego ejecuta `python --version` dentro del entorno activado. |
| Falta Pygame o Pytest | Activa `.venv` y repite `python -m pip install -r requirements.txt`. Si la instalación intenta compilar Pygame en una versión reciente de Python, usa un entorno creado con Python 3.12. |
| PowerShell bloquea el script de activación | Ejecuta `& .\.venv\Scripts\python.exe -m pip install -r requirements.txt` y luego `& .\.venv\Scripts\python.exe main.py`. |
| No se importa `ui.app` | Ejecuta desde la raíz del repositorio y comprueba que tu copia de `main` esté actualizada. |
| No se encuentra un PNG | Comprueba que `assets/images/` contiene `coin.png`, `red-coin.png`, `yoshi-green.png` y `yoshi-red.png`. |
| Pygame no puede abrir la ventana | Ejecuta el juego desde una sesión de escritorio con acceso a la pantalla. Una sesión SSH sin acceso gráfico no permite jugar en una ventana visible. |
