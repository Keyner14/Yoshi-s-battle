---
name: "Yoshi's Battle"
description: "Un duelo de saltos en una pradera retro."
colors:
  sky: "#9edcf2"
  green: "#25714b"
  red: "#a22f37"
  gold: "#ffd66d"
  ink: "#213b33"
  muted: "#495d49"
  paper: "#fff6dc"
  white: "#fffdf2"
  brown: "#835235"
  line: "#d9bc8e"
  tile-light: "#e8be83"
  tile-dark: "#d69961"
typography:
  display:
    fontFamily: "Lato, DejaVu Sans, Arial"
    fontSize: "75px"
    fontWeight: 700
  headline:
    fontFamily: "Lato, DejaVu Sans, Arial"
    fontSize: "42px"
    fontWeight: 700
  title:
    fontFamily: "Lato, DejaVu Sans, Arial"
    fontSize: "31px"
    fontWeight: 700
  body:
    fontFamily: "DejaVu Sans, Noto Sans, Arial"
    fontSize: "20px"
    fontWeight: 400
  button:
    fontFamily: "Lato, DejaVu Sans, Arial"
    fontSize: "19px"
    fontWeight: 700
rounded:
  option: "10px"
  button: "12px"
  board-frame: "13px"
  scoreboard: "20px"
  menu-panel: "22px"
  result-panel: "24px"
spacing:
  scoreboard-inset: "24px"
  board-cell: "64px"
components:
  button-primary:
    backgroundColor: "{colors.green}"
    textColor: "{colors.white}"
    typography: "{typography.button}"
    rounded: "{rounded.button}"
    height: "52px"
  button-secondary:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.button}"
  difficulty-option:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.option}"
    height: "49px"
  difficulty-option-selected:
    backgroundColor: "{colors.gold}"
    textColor: "{colors.ink}"
    rounded: "{rounded.option}"
    height: "49px"
  scoreboard:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.scoreboard}"
    width: "362px"
  board-cell:
    backgroundColor: "{colors.tile-light}"
    size: "{spacing.board-cell}"
  board-cell-alternate:
    backgroundColor: "{colors.tile-dark}"
    size: "{spacing.board-cell}"
---

# Sistema de diseño de Yoshi's Battle

## Overview

**Creative North Star:** «Pradera retro»

El cielo azul, las colinas y el suelo de bloques enmarcan las pantallas. Los paneles crema dejan espacio para leer y los sprites aportados dan identidad a jugadores y monedas.

## Colors

El verde identifica a la máquina y a la acción principal. El rojo identifica al jugador humano. El dorado señala la dificultad seleccionada y los saltos disponibles. La tinta se usa para texto y contornos de énfasis. El texto secundario usa verde apagado. El crema sostiene los paneles, el marfil las acciones neutras y los tonos tierra el marco y las casillas.

## Typography

Los títulos y controles destacados usan Lato en negrita, con DejaVu Sans y Arial como alternativas. El texto regular usa DejaVu Sans, Noto Sans o Arial. La portada divide el título en dos líneas de 61 y 75 px. Durante la partida, el título baja a 42 px y las cifras del marcador usan 38 px.

## Layout

Ventana fija de 1040 × 720 px. El menú coloca la selección de dificultad a la izquierda y los sprites a la derecha. La partida alinea el tablero de 512 × 512 px a la izquierda y el marcador a la derecha, con 24 px de margen interior lateral. El resultado centra el panel y distribuye las puntuaciones en dos columnas.

## Elevation & Depth

Las capas del paisaje, los bordes y la luz superior de las casillas crean profundidad. Las siluetas elípticas del menú asientan los sprites sobre el césped.

## Shapes

Los botones y las opciones redondean sus esquinas en 12 y 10 px. Los paneles usan radios de 20–24 px y bordes de 2 px. Las casillas de 64 px son cuadradas y el marco de madera redondea las esquinas exteriores.

## Components

- **Acciones.** Fondo verde para jugar y repetir la partida, marfil para volver o elegir dificultad. El énfasis de puntero y el foco de teclado del resultado usan un contorno exterior de tinta.
- **Dificultad.** Cada opción muestra un círculo de selección, su nombre y la profundidad alineada a la derecha. La opción activa combina fondo dorado, nombre en negrita y círculo relleno.
- **Tablero.** Las casillas alternan tonos tierra. Los destinos legales tienen doble contorno de tinta y dorado, con un punto central si la casilla está vacía. El foco añade un borde crema. Una elipse bajo el sprite señala el turno activo.
- **Marcador.** Cada fila identifica al jugador con un sprite y un rótulo de color. Los puntos se alinean a la derecha, encima de la leyenda de monedas y el estado del turno.

## Do's and Don'ts

- Usa los sprites de `assets/images/` y conserva sus proporciones al escalarlos.
- Combina color, rótulos y formas para distinguir el turno, la selección y los destinos legales.
