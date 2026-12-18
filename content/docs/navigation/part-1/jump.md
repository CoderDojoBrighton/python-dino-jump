---
title: Jump!
weight: 3
---

# Part 1 - {{< param "title" >}}

This is the most important part of the whole game, so take your time.

To make a jump feel real we need **gravity**. We give the dino a **velocity**: how fast it's moving up or down. Every frame:

1. Gravity makes the velocity a little bit more "downwards".
2. The dino moves by its velocity.
3. If it has gone through the floor, we put it back on the floor and stop it.

When you press SPACE, we give the dino a big **upwards** velocity. Up is a **minus** number, because `y` gets smaller as you go up the screen. Gravity slowly turns it around until the dino falls back down.

- Add these lines just under the `GROUND = 260` line:

```python
GRAVITY = 1         # how fast the dino falls back down
JUMP_POWER = -17    # how hard the dino jumps (minus means upwards!)
```

- Add this line just under the three `dino` lines:

```python
velocity = 0
```

- Add this function to the end of your file. Pygame Zero calls `update` 60 times a second too, and it's where we move things.

```python
def update():
    global velocity

    # --- Jumping and falling ---
    velocity = velocity + GRAVITY
    dino.y = dino.y + velocity
    if dino.bottom >= GROUND:
        dino.bottom = GROUND
        velocity = 0
```

Now we need to spot the SPACE key. Pygame Zero calls `on_key_down` whenever a key is pressed.

- Add this function to the end of your file:

```python
def on_key_down(key):
    global velocity
    if (key == keys.SPACE or key == keys.UP) and dino.bottom >= GROUND:
        velocity = JUMP_POWER
```

- Press **Play** and press SPACE. Boing!

- `global velocity` tells Python "I want to change the `velocity` at the top of the file, not make a new one just inside this function". If you forget it, you'll get an `UnboundLocalError`.
- `>=` means "bigger than or equal to". `dino.bottom >= GROUND` means "the dino's feet are on (or through) the floor".
- In `on_key_down` we only allow a jump if the dino is on the ground. Otherwise you could jump in mid-air and fly away! The Up arrow key works too.

*Can you change `JUMP_POWER` to `-25` for a super jump, or `-8` for a tiny hop? Try `GRAVITY = 0.5` and `JUMP_POWER = -12` for a floaty moon jump!*

- Put them back to `-17` and `1` before carrying on.
