---
title: Running Legs
weight: 4
---

# Part 1 - {{< param "title" >}}

The dino looks like it's sliding. Let's make its legs move by swapping between two pictures, `dino_run1` and `dino_run2`, like a flip book. When it's in the air, we'll show `dino_jump` instead.

- Add a counter just under `velocity = 0`. It will go up by one every frame.

```python
steps = 0
```

- Change the `global` line at the top of your `update` function, so it includes `steps`:

```python
def update():
    global velocity, steps
```

- Add these lines to the end of your `update` function, lined up with the jumping code:

```python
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
```

- Press **Play**. The dino runs on the spot!

`%` gives you the **remainder** after dividing. `steps % 10` counts 0, 1, 2 ... 9 and then starts again at 0. For the first 5 of those we show one picture, and for the next 5 the other one. So the legs swap every 5 frames.

`dino.image` changes the dino's picture. When the picture changes, the dino stays centred in the same place, so we put its feet back on the ground afterwards.

*Can you change the `10` to `20` and the `5` to `10`? Does the dino run faster or slower? Why?*

- Put them back to `10` and `5` when you've finished.
