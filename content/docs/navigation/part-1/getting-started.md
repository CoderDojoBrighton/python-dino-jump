---
title: Getting Started
weight: 1
---

# Part 1 - {{< param "title" >}}

## Getting the pictures and sounds

- Download [dino-run-assets.zip](/python-dino-jump/dino-run-assets.zip) and unzip it. Inside are two folders, `images` and `sounds`.
- In Mu, click the **Images** button. This opens Mu's `images` folder. Copy all the pictures into it.
- Click the **Sounds** button and copy the sounds into Mu's `sounds` folder. You won't need them until Part 3.

Every picture comes in three versions: classic for the daytime, classic for the night-time, and colour. We'll use the classic daytime ones until Part 4.

| | Running | Ducking | Small cactus | Big cactus | Bird | Cloud |
| --- | --- | --- | --- | --- | --- | --- |
| Classic | <img src="/python-dino-jump/images/dino_run1.png" alt="dino"/> | <img src="/python-dino-jump/images/dino_duck1.png" alt="ducking dino"/> | <img src="/python-dino-jump/images/cactus_small.png" alt="small cactus"/> | <img src="/python-dino-jump/images/cactus_big.png" alt="big cactus"/> | <img src="/python-dino-jump/images/bird1.png" alt="bird"/> | <img src="/python-dino-jump/images/cloud.png" alt="cloud"/> |
| Colour | <img src="/python-dino-jump/images/colour_dino_run1.png" alt="colour dino"/> | <img src="/python-dino-jump/images/colour_dino_duck1.png" alt="colour ducking dino"/> | <img src="/python-dino-jump/images/colour_cactus_small.png" alt="colour small cactus"/> | <img src="/python-dino-jump/images/colour_cactus_big.png" alt="colour big cactus"/> | <img src="/python-dino-jump/images/colour_bird1.png" alt="colour bird"/> | <img src="/python-dino-jump/images/colour_cloud.png" alt="colour cloud"/> |

## Setting the scene

Every Pygame Zero game needs a window. We tell Pygame Zero how big it should be, and write a function called `draw` that paints the picture.

- Press the **New** button in Mu to open a new file and enter the following lines:

```python
# Dino Run - my first game!
WIDTH = 800
HEIGHT = 300
TITLE = "Dino Run"

GROUND = 260        # where the dino's feet touch the floor

BACKGROUND = (247, 247, 247)
GREY = (83, 83, 83)


def draw():
    screen.fill(BACKGROUND)
    screen.draw.line((0, GROUND - 5), (WIDTH, GROUND - 5), GREY)
```

- Press **Save** and save the file as dino.py
- Press **Play** to see what this code does.

<img src="/python-dino-jump/part-1/ground.webp" alt="A light grey window with a line across the bottom" style="width:400px;"/>

You should see a light grey window with a line across the bottom. That line is the desert floor.

- `WIDTH` and `HEIGHT` are the size of the window in **pixels** (tiny dots on the screen).
- Positions on the screen are measured from the **top-left corner**. `x` goes across to the right, and `y` goes **down**. So a big `y` number means near the bottom of the screen. That surprises most people!
- Colours are made of three numbers: how much **red, green and blue** to mix, each from 0 to 255. `(247, 247, 247)` is nearly white and `(83, 83, 83)` is dark grey.
- `draw` is a special function. Pygame Zero calls it about 60 times a second to paint the screen. `screen.draw.line` draws a line from one point to another.

- Press the **Stop** button to end your program. You have to do this even if you closed the new window.

*Can you change `BACKGROUND` to `(135, 206, 235)` for a blue sky? What colour do you get with `(255, 0, 0)`?*

- Change it back to `(247, 247, 247)` when you're done.
