---
title: Ducking
weight: 2
---

# Part 3 - {{< param "title" >}}

In the real game, once you've been running a while, flying pterodactyls appear. Some fly low, so you jump over them. Some fly in the middle, so you have to duck under them. Before we add the birds, the dino needs to learn to duck.

Holding the Down arrow makes the dino duck. We check it with `keyboard.down`, which is `True` while the key is held down.

- In your `update` function, find the `# --- Animation ---` part and add the new `elif` section, so it looks like this:

```python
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
```

`elif` means "else if". The ducking pictures are shorter, so we put the feet back on the ground each time.

In the real game, pressing Down while you're in the air makes you drop faster.

- In the `# --- Jumping and falling ---` part, add two lines so it looks like this:

```python
    # --- Jumping and falling ---
    velocity = velocity + GRAVITY
    if keyboard.down and dino.bottom < GROUND:
        velocity = velocity + 2          # press down in the air to drop faster
    dino.y = dino.y + velocity
    if dino.bottom >= GROUND:
        dino.bottom = GROUND
        velocity = 0
```

There's one small problem. If you crash while you're ducking, the taller `dino_dead` picture sinks into the ground.

- In your `crash` function, add two lines just under `dino.image = "dino_dead"`, so it looks like this:

```python
def crash():
    global game_over, high_score
    game_over = True
    dino.image = "dino_dead"
    if dino.bottom > GROUND:
        dino.bottom = GROUND             # the dead picture is taller than the ducking one
    if score > high_score:
        high_score = score
```

- Press **Play** and hold the Down arrow.

<img src="/python-dino-jump/part-3/duck.webp" alt="The dino ducking" style="width:400px;"/>

*Jump, then press Down while you're in the air. Can you feel the difference?*
