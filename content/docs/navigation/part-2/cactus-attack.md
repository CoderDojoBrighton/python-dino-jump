---
title: Cactus Attack
weight: 2
---

# Part 2 - {{< param "title" >}}

Here's a clever trick: the dino never actually moves forwards! Instead, the **cacti move towards the dino**. That makes it look like the dino is running.

We might have several cacti on the screen at once, so we keep them in a **list**. A list is like a shopping bag that can hold lots of things.

Cacti come in two sizes, and we'll pick one at random.

- Add this line at the very top of your file:

```python
import random
```

- Add these lines just under `steps = 0`

```python
obstacles = []
gap = 300
speed = 6
```

`obstacles` starts as an empty list. `speed` is how many pixels the cacti move each frame. `gap` is how far apart they are.

- In your `draw` function, add these two lines just before `dino.draw()`:

```python
    for obstacle in obstacles:
        obstacle.draw()
```

- Add this function to the end of your file. It makes a new cactus just off the right-hand edge of the screen.

```python
def add_obstacle():
    global gap
    obstacle = Actor(random.choice(["cactus_small", "cactus_big"]))
    obstacle.bottom = GROUND
    obstacle.left = WIDTH
    obstacles.append(obstacle)
    gap = random.randint(200, 450) + speed * 20
```

`random.choice` picks one thing from a list. `obstacles.append(...)` pops the new cactus into our list. Then we choose a random gap before the next one, so the game isn't predictable. The faster the game, the bigger the gap, so you've always got time to land.

- Add these lines to the end of your `update` function:

```python
    # --- Obstacles ---
    for obstacle in obstacles:
        obstacle.x = obstacle.x - speed

    if len(obstacles) > 0 and obstacles[0].right < 0:
        obstacles.pop(0)

    if len(obstacles) == 0 or obstacles[-1].x < WIDTH - gap:
        add_obstacle()
```

- The `for` loop moves **every** cactus in the list to the left.
- `obstacles[0]` is the **first** cactus in the list (the oldest one, furthest left). When it has gone completely off the left side (`right < 0`), `pop(0)` throws it away. Otherwise the list would grow forever.
- `obstacles[-1]` is the **last** cactus (the newest one). When it has moved far enough away from the right edge, it's time to add another.
- `len(obstacles)` tells you how many things are in the list.

- Press **Play**

<img src="/python-dino-jump/part-2/cacti.webp" alt="Cacti coming towards the dino" style="width:400px;"/>

Cacti come zooming towards you. Jump over them! Right now they go straight through you. We'll fix that next.

*Can you change `speed = 6` to `speed = 12`? Tricky!*

- Put it back to `6` when you've finished.
