"""Show the winner and offer a rematch or difficulty selection."""

import pygame

from game import GameState, PlayerType, get_scores, get_winner

from .game_screen import PLAYER_SPRITES
from .theme import BROWN, GREEN, LINE, MUTED, PAPER, RED, Theme

REPLAY = pygame.Rect(252, 499, 260, 52)
MENU = pygame.Rect(528, 499, 260, 52)
OUTCOMES = {
    PlayerType.HUMAN: "¡Ganaste!",
    PlayerType.MACHINE: "Gana la máquina",
    None: "Empate",
}


def draw_result(
    surface: pygame.Surface, theme: Theme, state: GameState,
    pointer: tuple[int, int], focus: int,
) -> None:
    surface.blit(theme.scenery, (0, 0))
    pygame.draw.rect(surface, PAPER, (219, 106, 602, 486), border_radius=24)
    pygame.draw.rect(surface, BROWN, (219, 106, 602, 486), 2, border_radius=24)
    winner = get_winner(state)
    theme.text(surface, OUTCOMES[winner], 50, (520, 138), bold=True, align="midtop")
    theme.text(surface, "Se recogieron todas las monedas.", 21, (520, 208), MUTED,
               align="midtop")
    pygame.draw.line(surface, LINE, (520, 260), (520, 462), 2)
    scores = get_scores(state)
    for player, label, color, x in (
        (PlayerType.HUMAN, "Tú · Rojo", RED, 381),
        (PlayerType.MACHINE, "Máquina · Verde", GREEN, 659),
    ):
        theme.sprite(surface, PLAYER_SPRITES[player], 104, (x, 367), align="midbottom")
        theme.text(surface, label, 20, (x, 380), color, bold=True, align="midtop")
        theme.text(surface, f"{scores[player]} puntos", 30, (x, 415), bold=True, align="midtop")
    theme.button(surface, REPLAY, "Volver a jugar", active=True,
                 focused=focus == 0 or REPLAY.collidepoint(pointer))
    theme.button(surface, MENU, "Elegir dificultad",
                 focused=focus == 1 or MENU.collidepoint(pointer))
