"""
Contains `Input` and `Output` classes.
"""

import pygame


class Input:
    def __init__(self) -> None:
        self._prev_keys = pygame.key.get_pressed()
        self._keys = self._prev_keys

        self._prev_mouse = pygame.mouse.get_pressed(num_buttons=5)
        self._mouse = self._prev_mouse

        self._consumed_press_keys: set[int] = set()
        self._consumed_press_buttons: set[int] = set()
        self._prev_mouse_pos = pygame.mouse.get_pos()
        self._mouse_pos = self._prev_mouse_pos

    def update(self):
        # Save previous state
        self._prev_keys = self._keys
        self._prev_mouse = self._mouse
        self._prev_mouse_pos = self._mouse_pos

        # Read current state
        self._keys = pygame.key.get_pressed()
        self._mouse = pygame.mouse.get_pressed(num_buttons=5)
        self._mouse_pos = pygame.mouse.get_pos()

        self._consumed_press_keys.clear()
        self._consumed_press_buttons.clear()

    def key_hold(self, *keys: int) -> bool:
        """Returns True as long as any of the provided keys is held."""
        return any(self._keys[k] for k in keys)

    def key_pressed(self, *keys: int) -> bool:
        """Returns True only once on the frame the key was pressed."""
        for k in keys:
            if (
                self._keys[k]
                and not self._prev_keys[k]
                and k not in self._consumed_press_keys
            ):
                self._consumed_press_keys.add(k)
                return True
        return False

    def key_released(self, *keys: int) -> bool:
        """Returns True only on the frame the key was released."""
        return any(not self._keys[k] and self._prev_keys[k] for k in keys)

    def any_key_pressed(self) -> bool:
        """Returns True if any key was pressed this frame."""
        return self.key_pressed(*[k for k, pressed in enumerate(self._keys) if pressed])

    def mouse_pressed(self, mouse_button: int = 0) -> bool:
        """Returns True only once on the frame the mouse button was pressed.

        mouse_button: 0=LMB, 1=RMB, 2=MMB
        """
        if (
            self._mouse[mouse_button]
            and not self._prev_mouse[mouse_button]
            and mouse_button not in self._consumed_press_buttons
        ):
            self._consumed_press_buttons.add(mouse_button)
            return True
        return False

    def mouse_released(self, mouse_button: int = 0) -> bool:
        """Returns True only on the frame the mouse button was released."""
        return self._prev_mouse[mouse_button] and not self._mouse[mouse_button]

    def get_mouse_pos(self) -> tuple[int, int]:
        return self._mouse_pos

    def get_mouse_delta(self) -> tuple[int, int]:
        """Returns the mouse movement delta since the previous frame."""
        return self._mouse_pos[0] - self._prev_mouse_pos[0], self._mouse_pos[
            1
        ] - self._prev_mouse_pos[1]

    def mouse_hold(self, mouse_button: int = 0) -> bool:
        return self._mouse[mouse_button]
