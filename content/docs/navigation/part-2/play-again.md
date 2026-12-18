---
title: Play Again
weight: 5
---

# Part 2 - {{< param "title" >}}

At the moment you have to press **Stop** and **Play** to have another go. Let's make SPACE start a new game.

- Add this function to the end of your file. It puts everything back to how it started.

```python
def reset():
    global velocity, speed, score, game_over
    obstacles.clear()
    dino.image = "dino_run1"
    dino.bottom = GROUND
    velocity = 0
    speed = 6
    score = 0
    game_over = False
```

`obstacles.clear()` empties the list, so all the cacti disappear. The high score isn't reset, so you can try to beat it.

- Change your `on_key_down` function, so it looks like this:

```python
def on_key_down(key):
    global velocity
    if game_over:
        if key == keys.SPACE:
            reset()
        return
    if (key == keys.SPACE or key == keys.UP) and dino.bottom >= GROUND:
        velocity = JUMP_POWER
```

When the game is over, SPACE starts a new game, and `return` stops the rest of the function, so the dino doesn't jump straight away.

- Let the player know they can play again. In your `draw` function, add a second line inside the `if game_over:` part:

```python
    if game_over:
        screen.draw.text("G A M E   O V E R", center=(WIDTH / 2, 100), color=GREY, fontsize=40)
        screen.draw.text("Press SPACE to play again", center=(WIDTH / 2, 140), color=GREY, fontsize=24)
```

- Press **Play**

<img src="/python-dino-jump/part-2/game_over.webp" alt="Press SPACE to play again" style="width:400px;"/>

You now have a proper game! Challenge a friend or a grown-up to beat your high score.
