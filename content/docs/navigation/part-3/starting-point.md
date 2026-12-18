---
title: Starting Point
weight: 1
---

# Part 3 - {{< param "title" >}}

At this point your code should look like this:

```python
import random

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
obstacles = []
gap = 300
speed = 6
game_over = False
score = 0
high_score = 0


def draw():
    screen.fill(BACKGROUND)
    screen.draw.line((0, GROUND - 5), (WIDTH, GROUND - 5), GREY)
    for obstacle in obstacles:
        obstacle.draw()
    dino.draw()
    scores = "HI " + str(int(high_score)).zfill(5) + "   " + str(int(score)).zfill(5)
    screen.draw.text(scores, topright=(WIDTH - 20, 20), color=GREY, fontsize=30)
    if game_over:
        screen.draw.text("G A M E   O V E R", center=(WIDTH / 2, 100), color=GREY, fontsize=40)
        screen.draw.text("Press SPACE to play again", center=(WIDTH / 2, 140), color=GREY, fontsize=24)


def update():
    global velocity, steps, speed, score
    if game_over:
        return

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

    # --- Obstacles ---
    for obstacle in obstacles:
        obstacle.x = obstacle.x - speed

    if len(obstacles) > 0 and obstacles[0].right < 0:
        obstacles.pop(0)

    if len(obstacles) == 0 or obstacles[-1].x < WIDTH - gap:
        add_obstacle()

    # --- Crashing ---
    for obstacle in obstacles:
        if hit(dino, obstacle):
            crash()
            return

    # --- Score and speed ---
    score = score + 0.15
    speed = 6 + score / 150
    if speed > 13:
        speed = 13


def on_key_down(key):
    global velocity
    if game_over:
        if key == keys.SPACE:
            reset()
        return
    if (key == keys.SPACE or key == keys.UP) and dino.bottom >= GROUND:
        velocity = JUMP_POWER


def add_obstacle():
    global gap
    obstacle = Actor(random.choice(["cactus_small", "cactus_big"]))
    obstacle.bottom = GROUND
    obstacle.left = WIDTH
    obstacles.append(obstacle)
    gap = random.randint(200, 450) + speed * 20


def hit(a, b):
    # Slightly smaller boxes than the pictures, so near misses feel fair
    box_a = Rect(a.left + 6, a.top + 6, a.width - 12, a.height - 12)
    box_b = Rect(b.left + 6, b.top + 6, b.width - 12, b.height - 12)
    return box_a.colliderect(box_b)


def crash():
    global game_over, high_score
    game_over = True
    dino.image = "dino_dead"
    if score > high_score:
        high_score = score


def reset():
    global velocity, speed, score, game_over
    obstacles.clear()
    dino.image = "dino_run1"
    dino.bottom = GROUND
    velocity = 0
    speed = 6
    score = 0
    game_over = False
```
