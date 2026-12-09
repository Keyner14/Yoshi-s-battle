"""Drive the screens and connect user input to the engine and Minimax."""

from concurrent.futures import Future, ThreadPoolExecutor

import pygame

from ai import Difficulty, get_best_move, get_depth_for_difficulty
from game import (
    GameState, PlayerType, Position, apply_move, get_valid_moves, initialize_game, is_game_over,
)

from . import game_screen, menu, result_screen
from .theme import SIZE, Theme

CONFIRM_KEYS = (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE)
PREVIOUS_KEYS = (pygame.K_UP, pygame.K_LEFT)
NEXT_KEYS = (pygame.K_DOWN, pygame.K_RIGHT, pygame.K_TAB)


class App:
    def __init__(self, window: pygame.Surface, worker: ThreadPoolExecutor) -> None:
        self.window = window
        self.theme = Theme()
        self.worker = worker
        self.state: GameState | None = None
        self.difficulty = Difficulty.BEGINNER
        self.pending_move: Future[Position] | None = None
        self.machine_ready_at = 0
        self.move_focus: int | None = None
        self.result_focus = 0

    def start_game(self) -> None:
        self.state = initialize_game()
        self.prepare_machine_turn()
        self.result_focus = 0

    def prepare_machine_turn(self) -> None:
        self.machine_ready_at = pygame.time.get_ticks() + 300
        self.move_focus = None

    def return_to_menu(self) -> None:
        if self.pending_move is not None:
            self.pending_move.cancel()
            self.pending_move = None
        self.state = None

    def update(self) -> None:
        state = self.state
        if state is None or is_game_over(state) or state.turn is not PlayerType.MACHINE:
            return
        if self.pending_move is None:
            depth = get_depth_for_difficulty(self.difficulty)
            self.pending_move = self.worker.submit(get_best_move, state, depth)
        elif self.pending_move.done() and pygame.time.get_ticks() >= self.machine_ready_at:
            self.state = apply_move(state, self.pending_move.result())
            self.pending_move = None

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            key = event.key
            point = None
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            key = None
            point = event.pos
        else:
            return

        state = self.state
        if state is None:
            self.handle_menu(key, point)
        elif key == pygame.K_ESCAPE:
            self.return_to_menu()
        elif is_game_over(state):
            self.handle_result(key, point)
        elif point is not None and game_screen.MENU.collidepoint(point):
            self.return_to_menu()
        elif state.turn is PlayerType.HUMAN:
            self.handle_human_turn(state, key, point)

    def handle_menu(self, key: int | None, point: tuple[int, int] | None) -> None:
        if point is not None:
            for difficulty, rect in zip(menu.DIFFICULTIES, menu.OPTIONS):
                if rect.collidepoint(point):
                    self.difficulty = difficulty
                    return
            if menu.PLAY.collidepoint(point):
                self.start_game()
        elif key in CONFIRM_KEYS:
            self.start_game()
        elif key in PREVIOUS_KEYS + NEXT_KEYS:
            index = menu.DIFFICULTIES.index(self.difficulty)
            step = -1 if key in PREVIOUS_KEYS else 1
            self.difficulty = menu.DIFFICULTIES[(index + step) % len(menu.DIFFICULTIES)]

    def handle_result(self, key: int | None, point: tuple[int, int] | None) -> None:
        if key in PREVIOUS_KEYS + NEXT_KEYS:
            self.result_focus = 1 - self.result_focus
            return
        if point is not None:
            if result_screen.REPLAY.collidepoint(point):
                self.start_game()
            elif result_screen.MENU.collidepoint(point):
                self.return_to_menu()
        elif key in CONFIRM_KEYS:
            if self.result_focus == 0:
                self.start_game()
            else:
                self.return_to_menu()

    def handle_human_turn(
        self, state: GameState, key: int | None, point: tuple[int, int] | None,
    ) -> None:
        moves = get_valid_moves(state, PlayerType.HUMAN)
        destination = None
        if point is not None:
            destination = game_screen.board_position(point)
        elif key in PREVIOUS_KEYS + NEXT_KEYS:
            step = -1 if key in PREVIOUS_KEYS else 1
            if self.move_focus is None:
                self.move_focus = len(moves) - 1 if step == -1 else 0
            else:
                self.move_focus = (self.move_focus + step) % len(moves)
        elif key in CONFIRM_KEYS and self.move_focus is not None:
            destination = moves[self.move_focus]
        if destination is not None and destination in moves:
            self.state = apply_move(state, destination)
            self.prepare_machine_turn()

    def draw(self) -> None:
        pointer = pygame.mouse.get_pos()
        state = self.state
        if state is None:
            menu.draw_menu(self.window, self.theme, self.difficulty, pointer)
        elif is_game_over(state):
            result_screen.draw_result(self.window, self.theme, state, pointer, self.result_focus)
        else:
            moves = get_valid_moves(state, PlayerType.HUMAN) if state.turn is PlayerType.HUMAN else []
            selected = moves[self.move_focus] if self.move_focus is not None else None
            game_screen.draw_game(self.window, self.theme, state, self.difficulty,
                                  moves, selected, pointer)


def run() -> None:
    """Open the desktop window and run the event loop until the player exits."""
    pygame.display.init()
    pygame.font.init()
    try:
        window = pygame.display.set_mode(SIZE)
        pygame.display.set_caption("Yoshi's Battle")
        clock = pygame.time.Clock()
        with ThreadPoolExecutor(max_workers=1) as worker:
            app = App(window, worker)
            try:
                while True:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            return
                        app.handle_event(event)
                    app.update()
                    app.draw()
                    pygame.display.flip()
                    clock.tick(60)
            finally:
                app.return_to_menu()
    finally:
        pygame.quit()
