"""
Conatins Scene class
"""

from collections.abc import Callable


class Scene:
    """
    Scene class for ordering objects in game.
    Usage:
        scene = Scene()
        with scene.content:
            obj1 = Sprite(...)
            obj2 = Sprite(...)

        @scene.define
        def main():
            print(f"Hello. I have {len(scene.sprites)} objects.")
    """

    open_scene: "None | Scene" = None
    active_scene_id: int = -1
    active_scene: "None | Scene" = None
    scenes_num: int = 0

    @classmethod
    def get_open_scene(cls) -> "Scene | None":
        return cls.open_scene

    @classmethod
    def get_active_scene(cls) -> "Scene | None":
        return cls.active_scene

    class SceneObjectsContext:
        def __init__(self, scene: "Scene"):
            self.scene = scene

        def __enter__(self):
            Scene.open_scene = self.scene
            return self

        def __exit__(self, *args: object):
            Scene.open_scene = None

    class SceneDefineDecorator:
        def __init__(self, scene: "Scene"):
            self.scene = scene

        def __call__(self, func: Callable[[], None]) -> Callable[[], None]:
            self.scene.user_define = func
            return func

    def __init__(self):
        from gama.engine import Engine

        Engine().append_scene(self)

        self.id = Scene.scenes_num
        Scene.scenes_num += 1
        Scene.active_scene_id = self.id
        Scene.active_scene = self

        self.sprites: list[object] = []

        self.content = Scene.SceneObjectsContext(self)
        self.define = Scene.SceneDefineDecorator(self)
        self.user_define: Callable[[], None] = self.update_all

        self.paused: bool = False

    def set_active(self):
        Scene.active_scene_id = self.id
        Scene.active_scene = self

    def is_active(self):
        return (Scene.active_scene_id == self.id) and (not self.paused)

    def pause(self):
        self.paused = True

    def unpause(self):
        self.paused = False

    def update_all(self):
        try:
            for s in self.sprites:
                s.update()  # type: ignore

        except Exception as e:  # noqa: BLE001
            raise RuntimeError(f"Error occured during scene's entities update: {e}")

    def update(self):
        if self.is_active():  # only update if scene is active
            self.user_define()

    def clear(self):
        self.sprites.clear()
