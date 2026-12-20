"""
Contains Sound module.
"""

from pathlib import Path

from pygame import mixer


class Sound:
    def __init__(self) -> None:
        super().__init__()

        mixer.init()
        self.sounds: dict[str, mixer.Sound] = {}
        self.music_playing = False

    def load_sound(self, name: str, path: str | Path):
        """Load sounds and give it a name"""
        self.sounds[name] = mixer.Sound(Path(path))

    def play_sound(self, name: str, volume: float = 1.0, count: int = 1):
        """Play short sound"""
        if name in self.sounds:
            snd = self.sounds[name]
            snd.set_volume(volume)
            snd.play(count - 1)
        else:
            raise RuntimeError(f"Sound {name} was not found.")

    @staticmethod
    def play_sound_from_path(
        path_or_bytes: Path | bytes, volume: float = 1.0, count: int = 1
    ):
        snd = mixer.Sound(path_or_bytes)
        snd.set_volume(volume)
        snd.play(count - 1)

    def play_music(self, path: Path, volume: float = 1.0, loop: int = -1):
        """Play music in background"""
        mixer.music.load(path)
        mixer.music.set_volume(volume)
        mixer.music.play(loop)
        self.music_playing = True

    def stop_music(self):
        """Stops music, that is currently playing"""
        mixer.music.stop()
        self.music_playing = False

    def pause_music(self):
        """Pauses music"""
        mixer.music.pause()

    def continue_music(self):
        """Continues playing music"""
        mixer.music.unpause()

    def stop_all(self):
        """Stops all playing sounds"""
        mixer.stop()
        mixer.music.stop()
        self.music_playing = False
