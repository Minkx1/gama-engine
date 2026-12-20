"""
Contains `Time` class.
"""

import pygame


class Time:
    def __init__(self, max_fps: int = 0) -> None:
        self.max_fps = max_fps
        self.fps: float = 0  # actual fps that window runs
        self.dt: float = 0  # time in miliseconds that past after previous itteration
        self.Clock = pygame.time.Clock()
        self.time: float = 0
        self.cooldowns: list[Time.TimeCooldown] = []

    def set_max_fps(self, max_fps: int = 0):
        self.max_fps = max_fps

    class TimeCooldown:
        def __init__(self, time: "Time", duration: float):
            """Initializes Cooldown. Duration must be in seconds."""
            super().__init__()

            self.time = time
            self.duration = duration * 1000
            self.start_time = 0

            time.cooldowns.append(self)

        def check(self):
            "Returns True if Cooldown's time has past and False in other case."
            return self.time.time - self.start_time >= self.duration

        def start(self):
            "Starts the Cooldown timer."
            self.start_time = self.time.time
            return self

    def Cooldown(self, delay: float):
        """Initializes cooldown with delay(in seconds)"""
        return Time.TimeCooldown(self, delay)

    def update(self):
        self.actual_fps = self.Clock.get_fps()
        self.dt = self.Clock.tick_busy_loop(self.max_fps)
        self.time = pygame.time.get_ticks()

        if self.dt <= 0:
            self.dt = 0.001
