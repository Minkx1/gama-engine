"""Draw functionality for gama-engine."""

from __future__ import annotations

from collections.abc import Sequence
from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from .window import Window

# aliases for drawing arguments types
Point = tuple[float, float]
Color = tuple[int, int, int] | tuple[int, int, int, int] | str
RectValue = tuple[float, float, float, float] | pygame.Rect

_window: Window | None = None


def _get_surface() -> pygame.Surface:
    global _window
    if _window is None:
        from .engine import Engine

        _window = Engine().window
    return _window.Surface


def line(
    start_pos: Point,
    end_pos: Point,
    color: Color,
    width: int = 1,
) -> pygame.Rect:
    return pygame.draw.line(_get_surface(), color, start_pos, end_pos, width)


def lines(
    points: Sequence[Point],
    color: Color,
    closed: bool = False,
    width: int = 1,
) -> pygame.Rect:
    return pygame.draw.lines(_get_surface(), color, closed, points, width)


def rect(
    rect_val: RectValue,
    color: Color,
    width: int = 0,
    border_radius: int = -1,
) -> pygame.Rect:
    return pygame.draw.rect(_get_surface(), color, rect_val, width, border_radius)


def circle(
    center: Point,
    radius: float,
    color: Color,
    width: int = 0,
) -> pygame.Rect:
    return pygame.draw.circle(_get_surface(), color, center, radius, width)


def ellipse(
    rect_val: RectValue,
    color: Color,
    width: int = 0,
) -> pygame.Rect:
    return pygame.draw.ellipse(_get_surface(), color, rect_val, width)


def polygon(
    points: Sequence[Point],
    color: Color,
    width: int = 0,
) -> pygame.Rect:
    return pygame.draw.polygon(_get_surface(), color, points, width)


def arc(
    rect_val: RectValue,
    start_angle: float,
    stop_angle: float,
    color: Color,
    width: int = 1,
) -> pygame.Rect:
    return pygame.draw.arc(
        _get_surface(), color, rect_val, start_angle, stop_angle, width
    )
