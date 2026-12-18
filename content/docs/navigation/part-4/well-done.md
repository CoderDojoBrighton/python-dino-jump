---
title: Well Done!
weight: 5
---

# Part 4 - {{< param "title" >}}

You've written a complete Dino Run game, with jumping and ducking, cacti and pterodactyls, a game that speeds up, day and night, and two different looks! Take some time to enjoy playing your creation. Remember there are values in the code, like `JUMP_POWER`, `GRAVITY` and the top speed of 13, that you can tweak to make it more fun.

<img src="/python-dino-jump/part-4/classic_night.webp" alt="The finished game at night" style="width:400px;"/>

If you've done all of Part 4, your whole file should look like this:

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
NIGHT_BACKGROUND = (32, 33, 36)
LIGHT_GREY = (172, 172, 172)

# ---------- Colour mode ----------
SKY_BLUE = (135, 206, 235)
NIGHT_BLUE = (20, 30, 70)
SAND = (238, 210, 150)
NIGHT_SAND = (80, 70, 75)
DARK_SAND = (190, 150, 90)
NIGHT_DARK_SAND = (50, 45, 55)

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
darkness = 0         # 0 is daytime, 1 is night-time
colour_mode = False  # False is classic, True is colour

clouds = []
for i in range(3):
    cloud = Actor("cloud")
    cloud.x = random.randint(0, WIDTH)
    cloud.y = random.randint(40, 130)
    clouds.append(cloud)

pebbles = []
for i in range(30):
    pebbles.append([random.randint(0, WIDTH), random.randint(GROUND - 2, GROUND + 15)])

moon = Actor("moon")
moon.x = 600
moon.y = 60

stars = []
for i in range(25):
    stars.append([random.randint(0, WIDTH), random.randint(10, 180)])


def draw():
    if colour_mode:
        screen.fill(mix(SKY_BLUE, NIGHT_BLUE))
        ground = mix(DARK_SAND, NIGHT_DARK_SAND)
    else:
        screen.fill(mix(BACKGROUND, NIGHT_BACKGROUND))
        ground = mix(GREY, LIGHT_GREY)
    ink = mix(GREY, LIGHT_GREY)
    if darkness > 0.5:
        for star in stars:
            screen.draw.filled_rect(Rect(star[0], star[1], 2, 2), LIGHT_GREY)
        draw_actor(moon)
    for cloud in clouds:
        draw_actor(cloud)
    if colour_mode:
        screen.draw.filled_rect(Rect(0, GROUND - 5, WIDTH, HEIGHT - GROUND + 5), mix(SAND, NIGHT_SAND))
    screen.draw.line((0, GROUND - 5), (WIDTH, GROUND - 5), ground)
    for pebble in pebbles:
        screen.draw.line((pebble[0], pebble[1]), (pebble[0] + 3, pebble[1]), ground)
    for obstacle in obstacles:
        draw_actor(obstacle)
    draw_actor(dino)
    scores = "HI " + str(int(high_score)).zfill(5) + "   " + str(int(score)).zfill(5)
    screen.draw.text(scores, topright=(WIDTH - 20, 20), color=ink, fontsize=30)
    screen.draw.text("G: change graphics", topleft=(20, 20), color=ink, fontsize=20)
    if game_over:
        screen.draw.text("G A M E   O V E R", center=(WIDTH / 2, 100), color=ink, fontsize=40)
        screen.draw.text("Press SPACE to play again", center=(WIDTH / 2, 140), color=ink, fontsize=24)


def mix(day_colour, night_colour):
    red = day_colour[0] + (night_colour[0] - day_colour[0]) * darkness
    green = day_colour[1] + (night_colour[1] - day_colour[1]) * darkness
    blue = day_colour[2] + (night_colour[2] - day_colour[2]) * darkness
    return (int(red), int(green), int(blue))


def pic(name):
    if colour_mode:
        return "colour_" + name
    if darkness > 0.5:
        return "night_" + name
    return name


def draw_actor(actor):
    screen.blit(pic(actor.image), actor.topleft)


def update():
    global velocity, steps, speed, score, milestone, darkness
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

    # --- Day and night ---
    night = int(score) % 1000 >= 500
    if night and darkness < 1:
        darkness = min(darkness + 0.02, 1)
    if not night and darkness > 0:
        darkness = max(darkness - 0.02, 0)

    # --- Scenery ---
    moon.x = moon.x - 0.25
    if moon.right < 0:
        moon.left = WIDTH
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
    global velocity, colour_mode
    if key == keys.G:
        colour_mode = not colour_mode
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
    global velocity, speed, score, milestone, darkness, game_over
    obstacles.clear()
    dino.image = "dino_run1"
    dino.bottom = GROUND
    velocity = 0
    speed = 6
    score = 0
    milestone = 100
    darkness = 0
    game_over = False
```

If something isn't working, compare your program with this one, line by line.

# What next?

If you want to add more features to your game the Pygame Zero documentation will help:

https://pygame-zero.readthedocs.io/en/stable/

If you want to add something to the game then talk to a mentor about how you might do it. Here are a few things you might want to try:

- **Your own dino**: redraw the pictures as a different animal. A penguin? A robot? Keep the same file names and sizes
- **Big jumps and little jumps**: in the real game, a quick tap makes a small hop and holding SPACE makes a big jump. Hint: in `update`, if the dino is going up (`velocity < 0`) and `keyboard.space` is **not** held, add extra gravity
- **Cactus groups**: the real game sometimes has two or three cacti side by side. Can you make `add_obstacle` sometimes add two cacti next to each other?
- **Flashing score**: make the score flash for a moment each time you pass 100 points
- **Press SPACE to start**: make the game wait on a title screen until the player presses SPACE for the first time
- **A third look**: add a set of pictures that start with `space_`, and make G switch between three looks
