"""
Contains `Sprite` and `Asset` classes
"""

from pathlib import Path

import pygame

from gama.window import Window


class Asset:
    """Stores original images/costumes without sprite state."""

    def __init__(self, *sources: str | pygame.Surface) -> None:
        if not sources:
            raise ValueError("Asset requires at least one image source.")

        self.images: list[pygame.Surface] = []
        for src in sources:
            if isinstance(src, str):
                self.images.append(pygame.image.load(Path(src)).convert_alpha())
            elif isinstance(src, pygame.Surface):  # type: ignore
                self.images.append(src.copy())
            else:
                raise TypeError("Unsupported source type for Asset.")

    def __getitem__(self, idx: int) -> pygame.Surface:
        return self.images[idx % len(self.images)]

    def __len__(self) -> int:
        return len(self.images)


class Sprite:
    """Basic class for creating sprites in scene."""

    def _scene_init(self) -> None:
        from gama.engine import Engine
        from gama.scene import Scene

        self.scene = Scene.get_open_scene()
        if not self.scene:
            raise RuntimeError(f"Sprite {self} was initialized out of Scene's content.")

        self.window: Window = Engine().window
        self.scene.sprites.append(self)

    def __init__(self, asset: Asset | None) -> None:
        self._scene_init()

        self.asset = asset
        self.pos: tuple[int, int] = (0, 0)
        self.asset_index: int = 0
        self.asset_len = len(asset) if asset else 1
        self.angle: float = 0.0
        self.size: tuple[int, int] = self.asset[0].get_size() if self.asset else (0, 0)

        self._dirty: bool = True
        self._image: pygame.Surface = (
            self.asset[0] if self.asset else pygame.Surface((0, 0))
        )

    @property
    def x(self) -> int:
        return self.pos[0]

    @property
    def y(self) -> int:
        return self.pos[1]

    @property
    def image(self) -> pygame.Surface:
        if not self.asset:
            raise ValueError("Sprite without asset tried accessing image property")

        if self._dirty:
            img = self.asset[self.asset_index]
            if img.get_size() != self.size:
                img = pygame.transform.scale(img, self.size)
            if self.angle != 0:
                img = pygame.transform.rotate(img, self.angle)
            self._image = img
            self._dirty = False
        return self._image

    def update(self):
        self.draw()

    def draw(self):
        if not self.asset:
            raise ValueError("Sprite without asset tried calling draw() method")
        self.window.blit(self.image, self.get_rect().topleft)

    def get_rect(self) -> pygame.Rect:
        return self.image.get_rect(center=self.pos)

    def rotate(self, angle: float) -> None:
        """Rotates sprite by `angle` degrees."""
        self.angle += angle
        self._dirty = True

    def resize(self, width: int, height: int) -> None:
        """Resizes sprite to new size."""
        self.size = (width, height)
        self._dirty = True

    def set_index(self, new_index: int) -> None:
        """Changes current costume/frame index."""
        self.asset_index = new_index % self.asset_len
        self._dirty = True

    def goto(self, x: int, y: int):
        """Sets sprite center to location (x, y)"""
        self.pos = (x, y)

    def move(self, dx: int = 0, dy: int = 0):
        """Changes sprite's center location by (dx, dy)"""
        self.pos = (self.x + dx, self.y + dy)
