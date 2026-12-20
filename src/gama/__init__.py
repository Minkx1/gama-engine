from __future__ import annotations

import pygame

from .engine import Engine


def init(
    window_size: tuple[int, int] = (500, 500),
    window_caption: str = "Game",
    max_fps: int = 0,
    window_icon: str | pygame.Surface | None = None,
    console: bool = True,
) -> Engine:
    """Initializes game. Returns gama.Engine object"""
    return Engine(max_fps, window_size, window_caption, window_icon, console)


from . import draw as draw
from .keys import Keys as Keys
from .keys import Mods as Mods
from .scene import Scene as Scene
from .sprite import Asset as Asset
from .sprite import Sprite as Sprite
