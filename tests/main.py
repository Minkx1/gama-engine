import gama # importing gama
import pygame # additional imports
import random


SCREEN_W = 960
SCREEN_H = 540
TEMP = 65
points: list[tuple[int, int]] = [(SCREEN_W//2, SCREEN_H//2)]


app = gama.Engine(window_caption="My Game", window_size=(SCREEN_W, SCREEN_H), max_fps=60) # actual engine object

sc1 = gama.Scene() # creating first(and the only) scene in the game
asset = gama.Asset("tests/assets/gamma.png") # creating asset(essentially just an image)
asset.resize(100, 100) # resizing for convenience

with sc1.content: # filling scene content
    main = gama.Sprite(asset) # creating `sprite` with previously prepared asset INSIDE of a `scene`
    main.goto(SCREEN_W//2, SCREEN_H//2) # setting our sprite's position to center of a window


@sc1.define # defining behaviour of scene
def sc1_update(): # this function is called each game `tick`
    app.window.Surface.fill("white") # filling screen white
    if len(points) > 1:
        pygame.draw.aalines(app.window.Surface, "green", False, points) # drawing green lines
    sc1.update_all() # Important! By default, scene ONLY updates sprites inside of it, but if you redefine its behaviour like here, you NEED to manualy call `update_all()`

    if app.input.key_pressed(gama.Keys.SPACE): # moving to random position in some range and saving it in `points` array
        pos = (random.randint(-TEMP, TEMP), random.randint(-TEMP, TEMP))
        main.move(*pos)
        points.append(main.pos)
    if app.input.key_pressed(gama.Keys.R): # returning to the start 
        main.goto(SCREEN_W//2, SCREEN_H//2)
        points.clear()
        points.append((250, 250))
        app.log("Reboot!") # logging some information to the terminal


sc1.set_active()
app.run(globals())