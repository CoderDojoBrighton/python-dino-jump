---
title: Keeping Score
weight: 4
---

# Part 2 - {{< param "title" >}}

A game needs a score! We'll add a score that goes up as you run and a high score, and make the game **speed up** as you go.

- Add these lines just under `game_over = False`

```python
score = 0
high_score = 0
```

- Change the `global` line at the top of your `update` function to:

```python
    global velocity, steps, speed, score
```

- Add these lines to the end of your `update` function:

```python
    # --- Score and speed ---
    score = score + 0.15
    speed = 6 + score / 150
    if speed > 13:
        speed = 13
```

The score goes up a tiny bit every frame, which is about 9 points a second. The speed gets faster as the score goes up, but we stop it at 13 so it never gets impossible.

- Show the score. In your `draw` function, add these lines just after `dino.draw()`:

```python
    scores = "HI " + str(int(high_score)).zfill(5) + "   " + str(int(score)).zfill(5)
    screen.draw.text(scores, topright=(WIDTH - 20, 20), color=GREY, fontsize=30)
```

`int()` chops off the decimal part, so 12.75 becomes 12. `str()` turns the number into text, and `zfill(5)` adds zeros at the front so it looks like `00012`, just like the real game.

Now let's remember the high score.

- Change your `crash` function, so it looks like this:

```python
def crash():
    global game_over, high_score
    game_over = True
    dino.image = "dino_dead"
    if score > high_score:
        high_score = score
```

- Press **Play**

<img src="/python-dino-jump/part-2/score.webp" alt="The score in the top-right corner" style="width:400px;"/>

Watch the score go up, and notice how the cacti get faster.
