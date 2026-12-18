---
title: Day and Night
weight: 2
---

# Part 4 - {{< param "title" >}}

In the real game, the sky goes dark as you run further. We'll make it night from 500 points to 1000 points, then day again until 1500, then night again, and so on.

At night everything swaps round: the sky goes dark and the pictures go light grey. We need two new colours.

- Add these lines just under `GREY = (83, 83, 83)`

```python
NIGHT_BACKGROUND = (32, 33, 36)
LIGHT_GREY = (172, 172, 172)
```

We don't want the sky to flick from white to black in one go. It should fade slowly, like a real sunset. We'll use a variable called `darkness` that goes from 0 (daytime) up to 1 (night-time).

- Add this line just under `milestone = 100` in your variables (the one with no spaces in front of it, not the one inside `reset`):

```python
darkness = 0         # 0 is daytime, 1 is night-time
```

Now we need three helper functions.

- Add these functions just above `def update():`

```python
def mix(day_colour, night_colour):
    red = day_colour[0] + (night_colour[0] - day_colour[0]) * darkness
    green = day_colour[1] + (night_colour[1] - day_colour[1]) * darkness
    blue = day_colour[2] + (night_colour[2] - day_colour[2]) * darkness
    return (int(red), int(green), int(blue))


def pic(name):
    if darkness > 0.5:
        return "night_" + name
    return name


def draw_actor(actor):
    screen.blit(pic(actor.image), actor.topleft)
```

- `mix` mixes a daytime colour and a night-time colour, like mixing paint. When `darkness` is 0 you get all daytime colour, when it's 1 you get all night colour, and when it's 0.5 you get half of each. `day_colour[0]` is the red number in the colour, `[1]` is green and `[2]` is blue.
- `pic` gives the name of the right picture. At night, `pic("dino_run1")` gives `"night_dino_run1"`, the light grey dino.
- `draw_actor` draws an Actor using the right picture. `screen.blit` draws a picture with its top-left corner at that spot.

The clever thing is that the rest of the game doesn't change at all. The dino's picture is still called `"dino_run1"` in the code. `draw_actor` just swaps in the night version when it draws it.

- Change your whole `draw` function, so it looks like this:

```python
def draw():
    screen.fill(mix(BACKGROUND, NIGHT_BACKGROUND))
    ink = mix(GREY, LIGHT_GREY)
    for cloud in clouds:
        draw_actor(cloud)
    screen.draw.line((0, GROUND - 5), (WIDTH, GROUND - 5), ink)
    for pebble in pebbles:
        screen.draw.line((pebble[0], pebble[1]), (pebble[0] + 3, pebble[1]), ink)
    for obstacle in obstacles:
        draw_actor(obstacle)
    draw_actor(dino)
    scores = "HI " + str(int(high_score)).zfill(5) + "   " + str(int(score)).zfill(5)
    screen.draw.text(scores, topright=(WIDTH - 20, 20), color=ink, fontsize=30)
    if game_over:
        screen.draw.text("G A M E   O V E R", center=(WIDTH / 2, 100), color=ink, fontsize=40)
        screen.draw.text("Press SPACE to play again", center=(WIDTH / 2, 140), color=ink, fontsize=24)
```

The sky uses `mix(BACKGROUND, NIGHT_BACKGROUND)`. Everything that was `GREY` now uses `ink`, which is grey in the day and light grey at night. Every Actor's `.draw()`, for the clouds, the obstacles and the dino, is now `draw_actor(...)`.

Now let's make it get dark.

- Add `darkness` to the `global` line at the top of your `update` function:

```python
    global velocity, steps, speed, score, milestone, darkness
```

- Add these lines just after the milestone lines in the `# --- Score and speed ---` part:

```python
    # --- Day and night ---
    night = int(score) % 1000 >= 500
    if night and darkness < 1:
        darkness = min(darkness + 0.02, 1)
    if not night and darkness > 0:
        darkness = max(darkness - 0.02, 0)
```

- `int(score) % 1000` is the remainder after dividing by 1000, so it counts 0 to 999 and starts again. When that's 500 or more, it's night.
- At night, `darkness` goes up a little every frame until it gets to 1. In the day it goes back down to 0. It takes 50 frames, a bit less than a second, to fade.
- `min` picks the smaller number and `max` picks the bigger number, so `darkness` never goes past 1 or below 0.

A new game should start in the daytime.

- In your `reset` function, add `darkness` to the `global` line, and add `darkness = 0` under `milestone = 100`:

```python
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

- Press **Play** and get past 500 points.

<img src="/python-dino-jump/part-4/night.webp" alt="Running at night" style="width:400px;"/>

*To see the night straight away, change `score = 0` at the top of your file (the one with no spaces in front of it) to `score = 480`. Change it back afterwards.*
