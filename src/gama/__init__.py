from .engine import Engine
from .scene import Scene
from .sprite import Sprite, Asset

# import pygame.constants as _pg_const

# globals().update({
#     name: value
#     for name, value in vars(_pg_const).items()
#     if name.startswith("K_")
# }) # adding key constants like pygame.K_SPACE, pygame.K_a...z etc.
from .keys import Keys, Mods