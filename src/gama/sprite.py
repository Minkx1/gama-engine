"""
Contains `Sprite` and `Asset` classes
"""

from pathlib import Path

import pygame

from gama.window import Window

class Asset:
    def __init__(self, *sources: str | pygame.Surface) -> None:
        self.angle = 0
        self.size: tuple[int, int] = (0, 0)

        self.og_images: list[pygame.Surface] = []
        self.images: list[pygame.Surface] = []

        if not sources:
            raise ValueError("Asset requires at least one image source.")

        for src in sources:
            if isinstance(src, str):
                self.og_images.append(pygame.image.load(Path(src)).convert_alpha())
            elif isinstance(src, pygame.Surface): # type: ignore
                self.og_images.append(src.copy())
            else:
                raise RuntimeError("Unsupported source type for Asset.")

        self.images = [img.copy() for img in self.og_images]
        self.index = 0
        self.size = self.image.get_size()

    @property
    def image(self) -> pygame.Surface:
        return self.images[self.index]
        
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

    def set_index(self, new_index: int):
        """Changes asset's images list index pointer"""
        self.index = new_index % len(self.og_images)
    
    def _reprocess(self):
        for idx in range(len(self.images)):
            img = pygame.transform.scale(self.og_images[idx], self.size)
            if self.angle != 0:
                img = pygame.transform.rotate(img, self.angle)
            self.images[idx] = img

class Sprite:
    """Basic class for creating sprites in scene."""

    def __init__(self, asset: Asset) -> None:
        from gama.engine import Engine
        from gama.scene import Scene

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