"""Shared layout, typography and sprites for the desktop game."""

from pathlib import Path

import pygame

SIZE = (1040, 720)
SKY = "#9edcf2"
INK = "#213b33"
MUTED = "#495d49"
PAPER = "#fff6dc"
WHITE = "#fffdf2"
GREEN = "#25714b"
RED = "#a22f37"
GOLD = "#ffd66d"
BROWN = "#835235"
LINE = "#d9bc8e"

IMAGE_DIR = Path(__file__).resolve().parents[1] / "assets" / "images"


class Theme:
    """Cache the fonts and scaled sprites used while drawing frames."""

    def __init__(self) -> None:
        self.fonts: dict[tuple[int, bool], pygame.font.Font] = {}
        self.sprites = {
            name: pygame.image.load(IMAGE_DIR / f"{name}.png").convert_alpha()
            for name in ("yoshi-green", "yoshi-red", "coin", "red-coin")
        }
        self.scaled: dict[tuple[str, int], pygame.Surface] = {}
        self.scenery = pygame.Surface(SIZE).convert()
        self._draw_landscape(self.scenery)

    def text(
        self, surface: pygame.Surface, value: str, size: int, position: tuple[int, int],
        color: str = INK, *, bold: bool = False, align: str = "topleft",
    ) -> None:
        key = (size, bold)
        if key not in self.fonts:
            families = ("lato", "dejavusans", "arial") if bold else ("dejavusans", "noto sans", "arial")
            self.fonts[key] = pygame.font.SysFont(families, size, bold=bold)
        label = self.fonts[key].render(value, True, color)
        surface.blit(label, label.get_rect(**{align: position}))

    def sprite(
        self, surface: pygame.Surface, name: str, height: int, position: tuple[int, int],
        *, align: str = "center",
    ) -> None:
        key = (name, height)
        if key not in self.scaled:
            image = self.sprites[name]
            width = round(image.get_width() * height / image.get_height())
            self.scaled[key] = pygame.transform.smoothscale(image, (width, height))
        sprite = self.scaled[key]
        surface.blit(sprite, sprite.get_rect(**{align: position}))

    def button(
        self, surface: pygame.Surface, rect: pygame.Rect, label: str, *,
        active: bool = False, focused: bool = False,
    ) -> None:
        pygame.draw.rect(surface, GREEN if active else WHITE, rect, border_radius=12)
        pygame.draw.rect(surface, INK if active else LINE, rect, 2, border_radius=12)
        if focused:
            pygame.draw.rect(surface, INK, rect.inflate(8, 8), 2, border_radius=15)
        self.text(surface, label, 19, rect.center, WHITE if active else INK,
                  bold=True, align="center")

    @staticmethod
    def _draw_landscape(surface: pygame.Surface) -> None:
        surface.fill(SKY)
        for x, y in ((75, 70), (482, 120), (805, 88), (945, 208)):
            pygame.draw.ellipse(surface, "#e3f7f4", (x, y + 20, 112, 28))
            pygame.draw.ellipse(surface, "#e3f7f4", (x + 26, y, 53, 43))
            pygame.draw.ellipse(surface, "#e3f7f4", (x + 58, y + 8, 39, 34))
        for color, rect in (
            ("#80bb8d", (-110, 416, 478, 342)),
            ("#83c490", (406, 360, 440, 420)),
            ("#69ae79", (738, 426, 390, 350)),
            ("#5d9f67", (160, 523, 390, 274)),
        ):
            pygame.draw.ellipse(surface, color, rect)
        pygame.draw.rect(surface, "#7cb359", (0, 632, 1040, 88))
        pygame.draw.rect(surface, "#a6d572", (0, 630, 1040, 10))
        pygame.draw.rect(surface, "#a26742", (0, 653, 1040, 67))
        for y in (653, 686):
            for x in range(-34 if y == 686 else 0, 1040, 68):
                pygame.draw.rect(surface, "#bd8050", (x + 2, y + 2, 64, 30), border_radius=4)
