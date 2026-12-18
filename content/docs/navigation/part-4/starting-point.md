---
title: Starting Point
weight: 1
---

# Part 4 - {{< param "title" >}}

In this part day turns into night as your score goes up, the moon and stars come out, and you can switch the whole game into colour.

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
milestone = 100

clouds = []
for i in range(3):
    cloud = Actor("cloud")
    cloud.x = random.randint(0, WIDTH)
    cloud.y = random.randint(40, 130)
    clouds.append(cloud)

pebbles = []
for i in range(30):
    pebbles.append([random.randint(0, WIDTH), random.randint(GROUND - 2, GROUND + 15)])


def draw():
    screen.fill(BACKGROUND)
    for cloud in clouds:
        cloud.draw()
    screen.draw.line((0, GROUND - 5), (WIDTH, GROUND - 5), GREY)
    for pebble in pebbles:
        screen.draw.line((pebble[0], pebble[1]), (pebble[0] + 3, pebble[1]), GREY)
    for obstacle in obstacles:
        obstacle.draw()
    dino.draw()
    scores = "HI " + str(int(high_score)).zfill(5) + "   " + str(int(score)).zfill(5)
    screen.draw.text(scores, topright=(WIDTH - 20, 20), color=GREY, fontsize=30)
    if game_over:
        screen.draw.text("G A M E   O V E R", center=(WIDTH / 2, 100), color=GREY, fontsize=40)
        screen.draw.text("Press SPACE to play again", center=(WIDTH / 2, 140), color=GREY, fontsize=24)


def update():
    global velocity, steps, speed, score, milestone
    if game_over:
        return

    # --- Jumping and falling ---
    velocity = velocity + GRAVITY
    if keyboard.down and dino.bottom < GROUND:
        velocity = velocity + 2          # press down in the air to drop faster
    dino.y = dino.y + velocity
    if dino.bottom >= GROUND:
        dino.bottom = GROUND
        velocity = 0

    # --- Animation ---
    steps = steps + 1
    if dino.bottom < GROUND:
        dino.image = "dino_jump"
    elif keyboard.down:
        if steps % 10 < 5:
            dino.image = "dino_duck1"
        else:
            dino.image = "dino_duck2"
        dino.bottom = GROUND
    else:
        if steps % 10 < 5:
            dino.image = "dino_run1"
        else:
            dino.image = "dino_run2"
        dino.bottom = GROUND

    # --- Obstacles ---
    for obstacle in obstacles:
        obstacle.x = obstacle.x - speed
        if obstacle.image == "bird1" or obstacle.image == "bird2":
            if steps % 20 < 10:
                obstacle.image = "bird1"
            else:
                obstacle.image = "bird2"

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
    if score >= milestone:
        sounds.point.play()
        milestone = milestone + 100

    # --- Scenery ---
    for cloud in clouds:
        cloud.x = cloud.x - 1
        if cloud.right < 0:
            cloud.left = WIDTH
            cloud.y = random.randint(40, 130)
    for pebble in pebbles:
        pebble[0] = pebble[0] - speed
        if pebble[0] < 0:
            pebble[0] = pebble[0] + WIDTH


def on_key_down(key):
    global velocity
    if game_over:
        if key == keys.SPACE:
            reset()
        return
    if (key == keys.SPACE or key == keys.UP) and dino.bottom >= GROUND:
        velocity = JUMP_POWER
        sounds.jump.play()


def add_obstacle():
    global gap
    if score > 200 and random.randint(1, 3) == 1:
        obstacle = Actor("bird1")
        obstacle.bottom = random.choice([GROUND, GROUND - 30, GROUND - 75])
    else:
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
    sounds.die.play()
    if dino.bottom > GROUND:
        dino.bottom = GROUND             # the dead picture is taller than the ducking one
    if score > high_score:
        high_score = score


def reset():
    global velocity, speed, score, milestone, game_over
    obstacles.clear()
    dino.image = "dino_run1"
    dino.bottom = GROUND
    velocity = 0
    speed = 6
    score = 0
    milestone = 100
    game_over = False
```
