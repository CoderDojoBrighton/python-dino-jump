---
title: Sounds
weight: 5
---

# Part 3 - {{< param "title" >}}

Pygame Zero plays sounds from the sounds folder with `sounds.name.play()`. Check that `jump.wav`, `die.wav` and `point.wav` are in Mu's `sounds` folder (click the **Sounds** button to open it). You can also download them here: [jump.wav](/python-dino-jump/sounds/jump.wav), [die.wav](/python-dino-jump/sounds/die.wav) and [point.wav](/python-dino-jump/sounds/point.wav).

- In your `on_key_down` function, add a line straight after `velocity = JUMP_POWER`, lined up with it:

```python
        velocity = JUMP_POWER
        sounds.jump.play()
```

- In your `crash` function, add a line just after `dino.image = "dino_dead"`:

```python
    dino.image = "dino_dead"
    sounds.die.play()
```

The real game also beeps every 100 points. We'll keep a `milestone`, which is the next score to beep at.

- Add this line just under `high_score = 0`, above `clouds = []`

```python
milestone = 100
```

- Add `milestone` to the `global` line at the top of your `update` function:

```python
    global velocity, steps, speed, score, milestone
```

- In the `# --- Score and speed ---` part, add three lines just after the `if speed > 13:` lines, so it looks like this:

```python
    # --- Score and speed ---
    score = score + 0.15
    speed = 6 + score / 150
    if speed > 13:
        speed = 13
    if score >= milestone:
        sounds.point.play()
        milestone = milestone + 100
```

- Finally, change your `reset` function so it puts the milestone back to 100. Add `milestone` to its `global` line, and add `milestone = 100` under `score = 0`:

```python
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

- Press **Play** and listen!

*Can you make your own sound effects? Free websites like jsfxr let you make retro game sounds. Save them as `.wav` files in the `sounds` folder.*
