---
title: Birds
weight: 3
---

# Part 3 - {{< param "title" >}}

Now for the pterodactyls! Some are low (jump over them), some are in the middle (duck under them) and some are high (just keep running).

- Change your `add_obstacle` function, so it looks like this:

```python
def add_obstacle():
    global gap
    if score > 200 and random.randint(1, 3) == 1:
        obstacle = Actor("bird1")
        obstacle.bottom = random.choice([GROUND, GROUND - 30, GROUND - 75])
    else:
        obstacle = Actor(random.choice(["cactus_small", "cactus_big"]))
        obstacle.bottom = GROUND
    obstacle.left = WIDTH
    obstacles.append(obstacle)
    gap = random.randint(200, 450) + speed * 20
```

Once your score is over 200, there's a 1 in 3 chance (`random.randint(1, 3) == 1`) that the next obstacle is a bird instead of a cactus. It picks one of three heights at random.

Birds should flap their wings, so we swap between two pictures, just like the dino's legs.

- In the `# --- Obstacles ---` part of your `update` function, change the first loop, so it looks like this:

```python
    for obstacle in obstacles:
        obstacle.x = obstacle.x - speed
        if obstacle.image == "bird1" or obstacle.image == "bird2":
            if steps % 20 < 10:
                obstacle.image = "bird1"
            else:
                obstacle.image = "bird2"
```

`obstacle.image` is the name of the obstacle's picture, so we can tell whether it's a bird. Birds flap every 10 frames, a bit slower than the dino runs.

- Press **Play** and get past 200 points. Watch out for birds!

<img src="/python-dino-jump/part-3/bird.webp" alt="Ducking under a bird" style="width:400px;"/>

*Want to practise ducking straight away? Change `score > 200` to `score > 0`. Change it back afterwards.*
