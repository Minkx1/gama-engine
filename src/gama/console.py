"""Console for gama-egnine"""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from .scene import Scene

if TYPE_CHECKING:
    from .engine import Engine


class Console:
    def __init__(self, engine: Engine) -> None:
        self.engine = engine
        self.showing: bool = False

        self.prev_scene: Scene | None = None
        self._bg_snapshot = pygame.Surface((0, 0))
        self._overlay = pygame.Surface((0, 0))

        self.console_scene = Scene()

        @self.console_scene.define
        def _():
            self.engine.window.Surface.blit(self._bg_snapshot, (0, 0))
            self.engine.window.Surface.blit(self._overlay, (0, 0))
            self.engine.window.render_text("* Your ad here ", 10, 10, color="Cyan")

    def handle_event(self, event: pygame.event.Event) -> None:
        """Catching grave press key for toggling console"""
        if event.type == pygame.KEYDOWN and event.scancode == pygame.KSCAN_GRAVE:
            if not self.showing:
                self.showing = True
                self.show()
            else:
                self.showing = False
                self.hide()

    def hide(self):
        if self.prev_scene:
            self.prev_scene.set_active()

    def show(self):
        self.prev_scene = Scene.get_active_scene()
        self._bg_snapshot = self.engine.window.Surface.copy()

        self.console_scene.set_active()

        self._overlay = pygame.Surface(
            self.engine.window.Surface.get_size(), pygame.SRCALPHA
        )
        self._overlay.fill((15, 15, 20, 150))
