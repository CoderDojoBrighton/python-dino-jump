---
title: Moon and Stars
weight: 3
---

# Part 4 - {{< param "title" >}}

A night sky needs a moon and some stars!

- Add these lines just under the `pebbles` lines (the `for` loop that adds the pebbles):

```python
moon = Actor("moon")
moon.x = 600
moon.y = 60

stars = []
for i in range(25):
    stars.append([random.randint(0, WIDTH), random.randint(10, 180)])
```

Each star is a list of two numbers, its `x` and `y`, just like the pebbles.

The moon and stars should only show at night. They go behind everything else, so we draw them first, just after the sky.

- In your `draw` function, add these lines just under the `ink = ...` line:

```python
    if darkness > 0.5:
        for star in stars:
            screen.draw.filled_rect(Rect(star[0], star[1], 2, 2), LIGHT_GREY)
        draw_actor(moon)
```

Each star is a tiny square, 2 pixels wide and 2 pixels tall.

The moon is a very long way away, so it moves really slowly.

- In your `update` function, add these lines at the start of the `# --- Scenery ---` part:

```python
    # --- Scenery ---
    moon.x = moon.x - 0.25
    if moon.right < 0:
        moon.left = WIDTH
```

- Press **Play** and get past 500 points.

<img src="/python-dino-jump/part-4/moon_and_stars.webp" alt="The moon and stars at night" style="width:400px;"/>

*Can you make the stars twinkle? Hint: only draw each star when `random.randint(1, 10) > 1`.*
