"""Draw the game and translate clicks into board coordinates."""

import pygame

from ai import Difficulty
from game import BOARD_SIZE, Coin, GameState, PlayerType, Position, get_scores, is_game_over

from .menu import LABELS
from .theme import BROWN, GOLD, GREEN, INK, LINE, MUTED, PAPER, RED, Theme

CELL_SIZE = 64
BOARD = pygame.Rect(62, 116, CELL_SIZE * BOARD_SIZE, CELL_SIZE * BOARD_SIZE)
MENU = pygame.Rect(646, 557, 314, 47)
PLAYER_SPRITES = {PlayerType.MACHINE: "yoshi-green", PlayerType.HUMAN: "yoshi-red"}
COIN_SPRITES = {Coin.NORMAL: "coin", Coin.SPECIAL: "red-coin"}


def cell_rect(position: Position) -> pygame.Rect:
    row, column = position
    return pygame.Rect(
        BOARD.x + column * CELL_SIZE, BOARD.y + row * CELL_SIZE, CELL_SIZE, CELL_SIZE,
    )


def board_position(point: tuple[int, int]) -> Position | None:
    if not BOARD.collidepoint(point):
        return None
    x, y = point
    return (y - BOARD.y) // CELL_SIZE, (x - BOARD.x) // CELL_SIZE


def draw_game(
    surface: pygame.Surface, theme: Theme, state: GameState, difficulty: Difficulty,
    legal_moves: list[Position], selected: Position | None, pointer: tuple[int, int],
) -> None:
    surface.blit(theme.scenery, (0, 0))
    theme.text(surface, "Yoshi’s Battle", 42, (48, 38), bold=True)
    theme.text(surface, f"{LABELS[difficulty]} · Profundidad {difficulty.value}", 19,
               (956, 69), align="midright")
    pygame.draw.rect(surface, BROWN, BOARD.inflate(26, 26), border_radius=13)
    pygame.draw.rect(surface, "#a06a44", BOARD.inflate(16, 16), 3, border_radius=8)
    hovered = board_position(pointer)
    for row in range(BOARD_SIZE):
        for column in range(BOARD_SIZE):
            position = (row, column)
            rect = cell_rect(position)
            color = "#e8be83" if (row + column) % 2 == 0 else "#d69961"
            pygame.draw.rect(surface, color, rect)
            pygame.draw.rect(surface, "#a7714d", rect, 1)
            pygame.draw.line(surface, "#f4d09a", (rect.x + 2, rect.y + 2),
                             (rect.right - 3, rect.y + 2), 2)
            if position in legal_moves:
                pygame.draw.rect(surface, INK, rect.inflate(-8, -8), 3, border_radius=10)
                pygame.draw.rect(surface, GOLD, rect.inflate(-12, -12), 2, border_radius=8)
                if state.board.coin_at(position) is None:
                    pygame.draw.circle(surface, INK, rect.center, 6)
            if position in legal_moves and position in (selected, hovered):
                pygame.draw.rect(surface, PAPER, rect.inflate(-4, -4), 3, border_radius=12)

    for position, coin in state.board.coins.items():
        theme.sprite(surface, COIN_SPRITES[coin], 40 if coin is Coin.SPECIAL else 32,
                     cell_rect(position).center)
    for player, name in PLAYER_SPRITES.items():
        rect = cell_rect(state.get_player(player).position)
        if player is state.turn and not is_game_over(state):
            pygame.draw.ellipse(surface, PAPER, (rect.x + 9, rect.bottom - 17, 46, 12))
            pygame.draw.ellipse(surface, INK, (rect.x + 9, rect.bottom - 17, 46, 12), 2)
        theme.sprite(surface, name, 53, (rect.centerx, rect.bottom - 7), align="midbottom")

    pygame.draw.rect(surface, PAPER, (622, 103, 362, 525), border_radius=20)
    pygame.draw.rect(surface, BROWN, (622, 103, 362, 525), 2, border_radius=20)
    theme.text(surface, "Marcador", 31, (646, 125), bold=True)
    scores = get_scores(state)
    for player, label, color, y in (
        (PlayerType.HUMAN, "Tú · Rojo", RED, 184),
        (PlayerType.MACHINE, "Máquina · Verde", GREEN, 258),
    ):
        theme.sprite(surface, PLAYER_SPRITES[player], 48, (672, y + 26))
        theme.text(surface, label, 20, (705, y + 26), color, bold=True, align="midleft")
        theme.text(surface, str(scores[player]), 38, (952, y + 25), bold=True, align="midright")
        pygame.draw.line(surface, LINE, (646, y + 61), (960, y + 61), 2)

    theme.text(surface, f"Monedas restantes: {len(state.board.coins)}", 20, (646, 346), bold=True)
    for name, label, x in (("coin", "1 punto", 667), ("red-coin", "3 puntos", 806)):
        theme.sprite(surface, name, 27, (x, 403))
        theme.text(surface, label, 17, (x + 20, 403), MUTED, align="midleft")

    if state.turn is PlayerType.HUMAN:
        title, hint = "Tu turno", "Elige una casilla marcada."
    else:
        title, hint = "Turno de la máquina", "Minimax está calculando el salto."
    theme.text(surface, title, 23, (646, 450), bold=True)
    theme.text(surface, hint, 18, (646, 483), MUTED)
    theme.button(surface, MENU, "Volver al menú", focused=MENU.collidepoint(pointer))
