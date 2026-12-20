import random

import gama

SCREEN_W = 960
SCREEN_H = 540
CENTER = (SCREEN_W // 2, SCREEN_H // 2)
STEP = 65

points: list[tuple[int, int]] = [CENTER]

app = gama.init(
    window_caption="GamaEngine Demo",
    window_size=(SCREEN_W, SCREEN_H),
    max_fps=60,
    window_icon="tests/assets/gamma.png",
)

sc1 = gama.Scene()
asset = gama.Asset("tests/assets/gamma.png")  # 1 asset for bunch of sprites

with sc1.content:
    main = gama.Sprite(asset)
    main.resize(100, 100)
    main.goto(*CENTER)

    mini = gama.Sprite(asset)
    mini.resize(45, 45)
    mini.goto(140, 140)


@sc1.define
def sc1_update():
    app.window.Surface.fill("white")

    if len(points) > 1:
        gama.draw.lines(points, "green", False, width=2)

    if app.input.key_hold(gama.Keys.Q):
        main.rotate(3)
    if app.input.key_hold(gama.Keys.E):
        main.rotate(-3)

    mini.rotate(-2)

    if app.input.key_pressed(gama.Keys.SPACE):
        dx = random.randint(-STEP, STEP)
        dy = random.randint(-STEP, STEP)
        main.move(dx, dy)
        points.append(main.pos)

    if app.input.key_pressed(gama.Keys.PLUS, gama.Keys.EQUALS):
        main.resize(main.size[0] + 15, main.size[1] + 15)
    if app.input.key_pressed(gama.Keys.MINUS):
        new_w = max(20, main.size[0] - 15)
        new_h = max(20, main.size[1] - 15)
        main.resize(new_w, new_h)

    if app.input.key_pressed(gama.Keys.R):
        main.goto(*CENTER)
        main.angle = 0
        main.resize(100, 100)
        points.clear()
        points.append(CENTER)
        app.log("Reboot!")

    sc1.update_all()

    app.window.render_text(
        "SPACE: jump | Q/E: rotate main | +/-: resize main | R: reset",
        10,
        10,
        size=16,
        color="black",
    )


sc1.set_active()
app.run(globals())
