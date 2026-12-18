---
title: Clouds and Pebbles
weight: 4
---

# Part 3 - {{< param "title" >}}

Let's make it look more like the real thing, with drifting clouds and a bumpy ground that scrolls past.

- Add these lines just under `high_score = 0`

```python
clouds = []
for i in range(3):
    cloud = Actor("cloud")
    cloud.x = random.randint(0, WIDTH)
    cloud.y = random.randint(40, 130)
    clouds.append(cloud)

pebbles = []
for i in range(30):
    pebbles.append([random.randint(0, WIDTH), random.randint(GROUND - 2, GROUND + 15)])
```

- `for i in range(3)` repeats the lines under it 3 times, so we get three clouds in random places.
- Each pebble is a tiny list of two numbers: its `x` and its `y`. So `pebbles` is a list of lists!

- Change the start of your `draw` function, so it draws the clouds first (they're at the back) and the pebbles after the ground line:

```python
def draw():
    screen.fill(BACKGROUND)
    for cloud in clouds:
        cloud.draw()
    screen.draw.line((0, GROUND - 5), (WIDTH, GROUND - 5), GREY)
    for pebble in pebbles:
        screen.draw.line((pebble[0], pebble[1]), (pebble[0] + 3, pebble[1]), GREY)
```

Keep the rest of your `draw` function as it was. Each pebble is a tiny line, 3 pixels long.

- Add these lines to the end of your `update` function:

```python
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
```

Clouds drift slowly (1 pixel a frame) because they're far away. Pebbles move at the same speed as the cacti, because they're on the ground. When anything goes off the left side, we move it back to the right side instead of making a new one.

- Press **Play**

<img src="/python-dino-jump/part-3/clouds.webp" alt="Clouds and pebbles" style="width:400px;"/>

*Can you add more clouds? Or make the clouds drift faster?*
