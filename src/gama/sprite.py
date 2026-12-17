"""
Contains `Sprite` and `Asset` classes
"""

from pathlib import Path

import pygame

from gama.engine import Engine
from gama.scene import Scene
from gama.window import Window

class Asset:
    def __init__(self, source: str | pygame.Surface) -> None:
        self.angle = 0
        self.size: tuple[int, int] = (0, 0)
        self._is_dirty = False  # flag for image transformation

        if isinstance(source, str):
            self.original_image = pygame.image.load(Path(source)).convert_alpha()
        elif isinstance(source, pygame.Surface): # type: ignore
            self.original_image = source.copy()
        else:
            raise RuntimeError("Unsupported source for Asset.")
    
        self.size = self.original_image.get_size()
        self.image = self.original_image

    def render(self, window: Window, pos: tuple[int, int]):
        """Renders asset on window. """
        window.blit(self.image, pos)

    def rotate(self, angle: float):
        """Rotates asset by `angle` degrees."""
        self.angle = self.angle + angle
        self._reprocess()

    def resize(self, width: int, height: int):
        """Resizes asset to new size."""
        self.size = (width, height)
        self._reprocess()
    
    def _reprocess(self):
        img = pygame.transform.scale(self.original_image, self.size)
        if self.angle != 0:
            img = pygame.transform.rotate(img, self.angle)
        self.image = img

class Sprite:
    """Basic class for creating sprites in scene."""

    def __init__(self, asset: Asset) -> None:
        self.scene = Scene.get_open_scene()
        if not self.scene:
            raise RuntimeError(f"Sprite {self} was initialized out of Scene's content.")

        self.window: Window = Engine().window
        
        self.scene.sprites.append(self)
        self.asset = asset

        self.pos: tuple[int, int] = (0, 0)

    def update(self):
        self.draw()

    def draw(self):
        if self.asset:
            self.asset.render(self.window, self.get_rect().topleft)

    def get_rect(self) -> pygame.Rect:
        r = pygame.Rect(0, 0, *self.asset.size)
        r.center = self.pos
        return r

    def goto(self, x: int, y: int):
        """Sets sprite center to location (x, y)"""
        self.pos = (x, y)
    
    def move(self, dx: int = 0, dy: int = 0):
        """Changes sprite's center location by (dx, dy)"""
        self.pos = (self.pos[0] + dx, self.pos[1] + dy)