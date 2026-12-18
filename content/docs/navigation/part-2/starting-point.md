---
title: Starting Point
weight: 1
---

# Part 2 - {{< param "title" >}}

At this point your code should look like this:

```python
# Dino Run - my first game!
WIDTH = 800
HEIGHT = 300
TITLE = "Dino Run"

GROUND = 260        # where the dino's feet touch the floor
GRAVITY = 1         # how fast the dino falls back down
JUMP_POWER = -17    # how hard the dino jumps (minus means upwards!)

BACKGROUND = (247, 247, 247)
GREY = (83, 83, 83)

dino = Actor("dino_run1")
dino.x = 80
dino.bottom = GROUND
velocity = 0
steps = 0


def draw():
    screen.fill(BACKGROUND)
    screen.draw.line((0, GROUND - 5), (WIDTH, GROUND - 5), GREY)
    dino.draw()


def update():
    global velocity, steps

    # --- Jumping and falling ---
    velocity = velocity + GRAVITY
    dino.y = dino.y + velocity
    if dino.bottom >= GROUND:
        dino.bottom = GROUND
        velocity = 0

    # --- Animation ---
    steps = steps + 1
    if dino.bottom < GROUND:
        dino.image = "dino_jump"
    else:
        if steps % 10 < 5:
            dino.image = "dino_run1"
        else:
            dino.image = "dino_run2"
        dino.bottom = GROUND


def on_key_down(key):
    global velocity
    if (key == keys.SPACE or key == keys.UP) and dino.bottom >= GROUND:
        velocity = JUMP_POWER
```
