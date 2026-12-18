---
title: Hello Dino
weight: 2
---

# Part 1 - {{< param "title" >}}

In Pygame Zero, a character in the game is called an **Actor**. We make one using the picture `dino_run1.png` from the images folder. We leave off the `.png`.

- Add these lines just under the `GREY = (83, 83, 83)` line, above `def draw():`

```python
dino = Actor("dino_run1")
dino.x = 80
dino.bottom = GROUND
```

- Add `dino.draw()` as the last line of your `draw` function, so it looks like this:

```python
def draw():
    screen.fill(BACKGROUND)
    screen.draw.line((0, GROUND - 5), (WIDTH, GROUND - 5), GREY)
    dino.draw()
```

- Press **Play**

<img src="/python-dino-jump/part-1/dino.webp" alt="The dino standing on the ground" style="width:400px;"/>

Your dinosaur is standing on the ground!

`dino.x` is how far across the dino is. `dino.bottom` is where its feet are. Setting the bottom to `GROUND` stands it on the floor.

*Can you change `dino.x` to `400`? Where does the dino go? What happens if you set `dino.bottom = 100`?*

- Put them back to `80` and `GROUND` when you've finished.
