"""Difficulty selection and the opening screen."""

import pygame

from ai import Difficulty
from .theme import GOLD, GREEN, INK, LINE, MUTED, PAPER, WHITE, Theme

DIFFICULTIES = tuple(Difficulty)
LABELS = {
    Difficulty.BEGINNER: "Principiante",
    Difficulty.INTERMEDIATE: "Intermedio",
    Difficulty.EXPERT: "Experto",
}
OPTIONS = tuple(pygame.Rect(89, 329 + index * 62, 365, 49) for index in range(3))
PLAY = pygame.Rect(89, 526, 365, 52)


def draw_menu(
    surface: pygame.Surface, theme: Theme, difficulty: Difficulty,
    pointer: tuple[int, int],
) -> None:
    surface.blit(theme.scenery, (0, 0))
    pygame.draw.ellipse(surface, "#558c49", (548, 595, 143, 23))
    pygame.draw.ellipse(surface, "#558c49", (811, 595, 151, 23))
    theme.sprite(surface, "yoshi-green", 211, (619, 610), align="midbottom")
    theme.sprite(surface, "yoshi-red", 232, (887, 610), align="midbottom")
    theme.sprite(surface, "coin", 51, (609, 350))
    theme.sprite(surface, "red-coin", 75, (752, 283))
    theme.sprite(surface, "coin", 55, (902, 321))

    pygame.draw.rect(surface, PAPER, (55, 83, 433, 532), border_radius=22)
    pygame.draw.rect(surface, "#af7b4d", (55, 83, 433, 532), 2, border_radius=22)
    theme.text(surface, "Yoshi’s", 61, (88, 101), GREEN, bold=True)
    theme.text(surface, "Battle", 75, (87, 155), INK, bold=True)
    theme.text(surface, "Salta en L y recoge monedas.", 20, (90, 247), MUTED)
    theme.text(surface, "Elige la dificultad", 20, (90, 292), bold=True)

    for option, rect in zip(DIFFICULTIES, OPTIONS):
        selected = option is difficulty
        pygame.draw.rect(surface, GOLD if selected else WHITE, rect, border_radius=10)
        border = INK if selected or rect.collidepoint(pointer) else LINE
        pygame.draw.rect(surface, border, rect, 2, border_radius=10)
        center = (rect.x + 22, rect.centery)
        pygame.draw.circle(surface, INK, center, 7, 2)
        if selected:
            pygame.draw.circle(surface, INK, center, 3)
        theme.text(surface, LABELS[option], 20, (rect.x + 42, rect.centery),
                   bold=selected, align="midleft")
        theme.text(surface, f"Prof. {option.value}", 16, (rect.right - 13, rect.centery),
                   MUTED, align="midright")
    theme.button(surface, PLAY, "Jugar", active=True, focused=PLAY.collidepoint(pointer))
