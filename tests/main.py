import gama
import pygame
import random

app = gama.Engine()

sc1 = gama.Scene()
asset = gama.Asset("tests/assets/gamma.png")
asset.resize(100, 100)

with sc1.content:
    main = gama.Sprite(asset)
    main.goto(250, 250)


TEMP = 65
points: list[tuple[int, int]] = [(250, 250)]

@sc1.define
def sc1_update():
    app.window.Surface.fill("white")
    if len(points) > 1:
        pygame.draw.aalines(app.window.Surface, "green", False, points)
    sc1.update_all()

    if app.input.key_pressed(gama.Keys.SPACE):
        pos = (random.randint(-TEMP, TEMP), random.randint(-TEMP, TEMP))
        main.move(*pos)
        points.append(main.pos)
    if app.input.key_pressed(gama.Keys.R):
        main.goto(250, 250)
        points.clear()
        points.append((250, 250))
        app.log("Reboot!")


sc1.set_active()
app.run(globals())