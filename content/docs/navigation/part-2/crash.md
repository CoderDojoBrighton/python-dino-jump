---
title: Crash!
weight: 3
---

# Part 2 - {{< param "title" >}}

Time to make the cacti dangerous. Every frame we check if the dino is touching any of them. If it is, it's game over.

- Add this line just under `speed = 6`

```python
game_over = False
```

- Add these functions to the end of your file:

```python
def hit(a, b):
    # Slightly smaller boxes than the pictures, so near misses feel fair
    box_a = Rect(a.left + 6, a.top + 6, a.width - 12, a.height - 12)
    box_b = Rect(b.left + 6, b.top + 6, b.width - 12, b.height - 12)
    return box_a.colliderect(box_b)


def crash():
    global game_over
    game_over = True
    dino.image = "dino_dead"
```

`hit` draws an invisible box around each picture and checks if the boxes overlap. We make the boxes a little smaller than the pictures. Otherwise you'd crash when the empty corner of the dino's picture touched the empty corner of the cactus picture, and that feels unfair!

- Add these lines to the end of your `update` function:

```python
    # --- Crashing ---
    for obstacle in obstacles:
        if hit(dino, obstacle):
            crash()
            return
```

When the game is over, everything should freeze.

- Add two lines at the start of your `update` function, just after the `global` line, so it starts like this:

```python
def update():
    global velocity, steps
    if game_over:
        return
```

`return` means "stop this function right now". So when `game_over` is `True`, nothing moves.

- Tell the player what happened. Add these lines to the end of your `draw` function:

```python
    if game_over:
        screen.draw.text("G A M E   O V E R", center=(WIDTH / 2, 100), color=GREY, fontsize=40)
```

Watch out: Pygame Zero uses the American spelling `color`, not `colour`. If you spell it the British way here, you'll get an error!

- Press **Play**. Try to crash into a cactus on purpose!

<img src="/python-dino-jump/part-2/crash.webp" alt="Game over after hitting a cactus" style="width:400px;"/>

*Change the `6`s and `12`s in `hit` to `0`s. Does the game feel fairer or less fair? Put them back afterwards.*
