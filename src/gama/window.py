"""
Contains `Window` class.
"""

import pygame

class Window:
    WINDOW_CAPTION = "{caption} | Powered by GamaEngine"
    TEXT_CACHE: dict[tuple[str, str | int, int, str | tuple[int, ...]], pygame.Surface] = {}

    def __init__(
        self,
        window_size: tuple[int, int] = (500, 500),
        window_caption: str = "Game",
        window_icon: str | pygame.Surface | None = None,
    ) -> None:

        self.logical_size = window_size  # the size of game virtual render
        self._caption = window_caption
        self._icon = window_icon
        self.is_fullscreen = False

        self.flags = pygame.SCALED | pygame.RESIZABLE
        try:
            self.Surface = pygame.display.set_mode(self.logical_size, self.flags)
        except pygame.error:
            self.Surface = pygame.display.set_mode(self.logical_size)

        self.set_caption(self._caption)
        self.set_icon(self._icon)

    def toggle_fullscreen(self):
        self.is_fullscreen = not self.is_fullscreen
        pygame.display.toggle_fullscreen()

    def set_caption(self, caption: str) -> str:
        from gama.engine import Engine
        format_caption = Window.WINDOW_CAPTION.format(caption=caption, version=Engine().VERSION)
        pygame.display.set_caption(format_caption)

        return format_caption

    def set_icon(self, icon_path: str | pygame.Surface | None) -> pygame.Surface | None:
        if not icon_path:
            return None
        if isinstance(icon_path, str):
            icon = pygame.image.load(icon_path).convert_alpha()
        else:
            icon = icon_path
        pygame.display.set_icon(icon)
        return icon

    def update(self):  
        pygame.display.flip()
        self.Surface.fill("black")
        
    def get_surface(self) -> pygame.Surface:
        return self.Surface
    
    def blit(self, source: pygame.Surface, dest: tuple[int, int]) -> None:
        self.Surface.blit(source, dest)

    def render_text(
        self,
        text: str,
        x: float,
        y: float,
        font: "str | pygame.font.Font" = "TimesNewRoman",
        size: int = 14,
        color: str| tuple[int, int, int] = "black",
        center: bool = False,
    ) -> pygame.Rect:
        """Render text on screen with caching.
        font can be str (name) or pygame.font.Font object.
        """
        # Normalize font name for cache key
        if isinstance(font, str):
            font_name = font
            font_obj = pygame.font.SysFont(font, size)
        else:
            font_name = id(font)  # Use object id for custom font objects
            font_obj = font
            size = font.get_linesize()
        
        if isinstance(color, str):
            color_tuple = color
        else:
            color_tuple = tuple(color)
        
        # --- CACHING ---
        # Create cache key from text, font, size, and color
        cache_key = (text, font_name, size, color_tuple)

        # Check if text surface is already cached
        if cache_key in Window.TEXT_CACHE:
            text_surf = Window.TEXT_CACHE[cache_key]
        else:
            # Render and cache the text surface
            text_surf = font_obj.render(text, True, color)
            Window.TEXT_CACHE[cache_key] = text_surf


        rect = text_surf.get_rect()
        pos = (int(x), int(y))
        if center:
            rect.center = pos
        else:
            rect.topleft = pos

        self.blit(text_surf, rect.topleft)
        return rect