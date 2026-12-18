---
title: Colour Mode
weight: 4
---

# Part 4 - {{< param "title" >}}

The classic grey look is great, but let's give the player a choice. Pressing **G** will switch the whole game into colour: a green dino, a blue sky, sandy ground and a purple pterodactyl. Pressing **G** again switches back.

<img src="/python-dino-jump/part-4/colour_day.webp" alt="Colour mode in the daytime" style="width:400px;"/>

We need some colours for the sky and the sand, by day and by night.

- Add these lines just under `LIGHT_GREY = (172, 172, 172)`

```python
# ---------- Colour mode ----------
SKY_BLUE = (135, 206, 235)
NIGHT_BLUE = (20, 30, 70)
SAND = (238, 210, 150)
NIGHT_SAND = (80, 70, 75)
DARK_SAND = (190, 150, 90)
NIGHT_DARK_SAND = (50, 45, 55)
```

- Add this line just under the `darkness = 0` line near the top of your file (the one with the comment after it, not the one inside `reset`)

```python
colour_mode = False  # False is classic, True is colour
```

Remember how `pic` chooses which picture to draw? In colour mode it should choose the colour pictures, which all start with `colour_`. The colour pictures work in the day and at night.

- Change your `pic` function, so it looks like this:

```python
def pic(name):
    if colour_mode:
        return "colour_" + name
    if darkness > 0.5:
        return "night_" + name
    return name
```

That's all it takes to swap every picture in the game!

The sky and ground need to change too. In colour mode we'll fill the ground with sand.

- Replace the first lines of your `draw` function, down to and including the `ink = ...` line, with these. Leave the stars and moon `if` part under them as it is.

```python
def draw():
    if colour_mode:
        screen.fill(mix(SKY_BLUE, NIGHT_BLUE))
        ground = mix(DARK_SAND, NIGHT_DARK_SAND)
    else:
        screen.fill(mix(BACKGROUND, NIGHT_BACKGROUND))
        ground = mix(GREY, LIGHT_GREY)
    ink = mix(GREY, LIGHT_GREY)
```

`ground` is the colour of the ground line and the pebbles, and `ink` is still the colour of the writing.

- Find the `screen.draw.line` that draws the ground line, and the pebble loop under it. Change them so they look like this:

```python
    if colour_mode:
        screen.draw.filled_rect(Rect(0, GROUND - 5, WIDTH, HEIGHT - GROUND + 5), mix(SAND, NIGHT_SAND))
    screen.draw.line((0, GROUND - 5), (WIDTH, GROUND - 5), ground)
    for pebble in pebbles:
        screen.draw.line((pebble[0], pebble[1]), (pebble[0] + 3, pebble[1]), ground)
```

The sand is a rectangle from the ground line down to the bottom of the window.

- Tell the player about the G key. In your `draw` function, add this line just after the `screen.draw.text(scores, ...)` line:

```python
    screen.draw.text("G: change graphics", topleft=(20, 20), color=ink, fontsize=20)
```

Finally, the G key. It should work at any time, even on the game over screen.

- Change your `on_key_down` function, so it looks like this:

```python
def on_key_down(key):
    global velocity, colour_mode
    if key == keys.G:
        colour_mode = not colour_mode
    if game_over:
        if key == keys.SPACE:
            reset()
        return
    if (key == keys.SPACE or key == keys.UP) and dino.bottom >= GROUND:
        velocity = JUMP_POWER
        sounds.jump.play()
```

`not` flips `True` to `False`, and `False` to `True`. We check for G before the `if game_over:` part, so it works even when the game is over.

- Press **Play** and press **G**. Then run until it gets dark!

<img src="/python-dino-jump/part-4/colour_night.webp" alt="Colour mode at night" style="width:400px;"/>

*Can you make your own colour pictures? Draw them the same size as the classic ones, and save them with `colour_` at the start of the name.*
