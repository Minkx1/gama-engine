import random

import gama

SCREEN_W = 500
SCREEN_H = 500
CENTER = (SCREEN_W // 2, SCREEN_H // 2)


class DVD(gama.Sprite):
    def __init__(self, asset: gama.Asset):
        super().__init__(asset)

        self.resize(100, 100)

        self.pos = (
            300 + random.randrange(-10, 10) * 10,
            200 + random.randrange(-10, 10) * 10,
        )
        self.dx, self.dy = 2, 2

        self.w, self.h = self.size[0] / 2, self.size[1] / 2

    def update(self):
        self.window.Surface.fill("white")

        if self.x - self.w < 0 or self.x + self.w > SCREEN_W:
            self.dx = -self.dx
        if self.y - self.h < 0 or self.y + self.h > SCREEN_H:
            self.dy = -self.dy
        self.move(self.dx, self.dy)

        self.draw()


points: list[tuple[int, int]] = [CENTER]

app = gama.init(
    window_caption="Bouncing ball DEMO",
    window_size=(SCREEN_W, SCREEN_H),
    max_fps=60,
    window_icon="demo/assets/gamma.png",
)

main_s = gama.Scene()
with main_s.content:
    dvd = DVD(gama.Asset("demo/assets/dvd.png"))


@main_s.define
def main_update():
    main_s.update_all()
    if app.input.key_pressed(gama.Keys.Q):
        app.quit()


app.run(globals())
