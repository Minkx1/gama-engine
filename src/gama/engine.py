"""
GamaEngine main Engine
"""

import sys
import threading
import traceback
from datetime import datetime
from typing import Any, Literal

import pygame

from gama.scene import Scene


class Engine:
    _instance: "Engine | None" = None
    _initialized: bool = False
    VERSION: str = "0.1.0"

    @staticmethod
    def get_version() -> str:
        return Engine.VERSION

    # @staticmethod
    # def get_instance() -> "Engine":
    #     i = Engine.INSTANCE
    #     if not i:
    #         raise RuntimeError("Engine Instance has not been initialized yet!")
    #     else:
    #         return i

    def __new__(cls, *args, **kwargs):  # type: ignore
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(
        self,
        max_fps: int = 0,
        window_size: tuple[int, int] = (500, 500),
        window_caption: str = "Game",
        window_icon: str | pygame.Surface | None = None,
        console: bool = True,
    ) -> None:
        if self._initialized:
            return
        self._initialized = True

        pygame.init()
        self.running = True
        # self.events:dict[str, list[Callable]] = {}

        from gama.input import Input
        from gama.sound import Sound
        from gama.time import Time
        from gama.window import Window

        self.time = Time(max_fps)
        self.window = Window(window_size, window_caption, window_icon)
        self.input = Input()
        self.sound = Sound()

        self.scenes: list[Scene] = []

        self.console = None

        if console:
            from gama.console import Console

            self.console: Console | None = Console(self)

    def append_scene(self, scene: Scene) -> None:
        self.scenes.append(scene)

    """ Utils """

    @staticmethod
    def log(msg: str, level: Literal["INFO", "ERROR", "WARNING", "SUCCESS"] = "INFO"):
        time_str = datetime.now().strftime("%H:%M:%S")
        color = "\033[94m"
        if level == "ERROR":
            color = "\033[91m"
        elif level == "WARNING":
            color = "\033[93m"
        elif level == "SUCCESS":
            color = "\033[92m"

        formated_msg = f"[{time_str}][{level}]{msg}"
        sys.stdout.write(f"\r\033[K{color}[{time_str}][{level}]\033[0m {msg}\n")

        if threading.current_thread().name != "REPL":
            sys.stdout.write(">>> ")

        sys.stdout.flush()

        return formated_msg

    def quit(self, exit_code: int = 0) -> None:
        if not self.running:
            return
        if exit_code == 0:
            lvl = "SUCCESS"
        else:
            lvl = "INFO"
        self.log("[CORE]: Quitting...", lvl)
        self.running = False

    def _repl(self, globals: dict[str, Any]) -> None:
        while True:
            try:
                cmd = input(">>> ")
                if cmd in ["quit()", "kill()"]:
                    self.log("User terminated execution.", "SUCCESS")
                    self.quit(0)
                    break
                else:
                    exec(cmd, globals)  # noqa: S102
            except (KeyboardInterrupt, EOFError):
                return

            except Exception as e:  # noqa: BLE001
                self.log(str(e), "ERROR")

    def run(self, globals_dict: dict[str, Any] | None = None) -> None:
        """Starts the game. If `globals()` is recieved as an argument(optional), starts REPL for debuging purposes"""
        if globals_dict:
            self._repl_thread = threading.Thread(
                target=self._repl, args=(globals_dict,), name="REPL", daemon=True
            )  # starting REPL thread
            self._repl_thread.start()

        exit_code = 0
        try:
            while self.running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.quit(0)
                        break

                    if self.console:
                        self.console.handle_event(event)

                if not self.running:
                    break

                self.window.update()
                self.time.update()
                self.input.update()

                for scn in self.scenes:
                    scn.update()

        except KeyboardInterrupt:
            self.log("User terminated process.", "WARNING")
            self.quit(0)

        except Exception:  # noqa: BLE001
            exit_code = 1
            self.log("Fatal error in main loop:\n" + traceback.format_exc(), "ERROR")
            self.quit(exit_code)

        finally:
            self.on_exit()
            pygame.quit()
            sys.exit(exit_code)

    def on_exit(self):
        """Method that will be called on game exit. You can override it to save data, make some actions or just print something."""
