# Python Dino Run

A step-by-step tutorial for building Dino Run, a copy of the Chrome "no internet" dinosaur game, in Python using [Pygame Zero](https://pygame-zero.readthedocs.io/) and the [Mu editor](https://codewith.mu/).

Jump over cacti, duck under pterodactyls, and see how far you can run. The game speeds up as you go, day turns into night, and you can switch between the classic grey look and a colour look with the G key.

The tutorial is published at https://coderdojobrighton.github.io/python-dino-jump

## What's in this repository

```text
python-dino-jump/
├── code/dino_run.py      # The finished game (with all the Part 4 extras)
├── code/make_sprites.py  # Draws the pixel-art pictures in all three looks
├── content/              # The tutorial pages (Markdown, built with Hugo)
├── static/               # Screenshots, the game's pictures and sounds, and the favicon
├── themes/hugo-book/     # The Hugo theme
└── hugo.toml             # Hugo settings
```

Every picture comes in three versions with the same size: classic (`dino_run1.png`), classic night (`night_dino_run1.png`) and colour (`colour_dino_run1.png`). They're in `static/images`, and bundled with the sounds in `static/dino-run-assets.zip`. To redraw them, run `python code/make_sprites.py static/images` (needs Pygame).

## The tutorial

1. **Part 1** - draw the desert, put the dino on it, and make it jump and run
2. **Part 2** - cacti to jump over, crashing, a score that speeds the game up, and play again
3. **Part 3** - ducking, flying birds, clouds and pebbles, and sounds
4. **Part 4** - day and night, the moon and stars, and colour mode

## Run the finished game

Open `code/dino_run.py` in Mu, switch to **Pygame Zero** mode and press **Play**. The game needs its pictures and sounds, so first copy the files from `static/images` into Mu's images folder and `static/sounds` into Mu's sounds folder (the **Images** and **Sounds** buttons in Mu open them).

Without Mu, install Pygame Zero and run it with `pgzrun`:

```bash
pip install pgzero
cp -r static/images static/sounds code/
pgzrun code/dino_run.py
```

## Controls

| Key | Action |
| --- | --- |
| Space or Up | Jump, or play again after a crash |
| Down | Duck, or drop faster in the air |
| G | Switch between classic and colour graphics |

## Working on the tutorial

The tutorial is built with [Hugo](https://gohugo.io/) and the [hugo-book](https://github.com/alex-shpak/hugo-book) theme. To preview it locally:

```bash
make docs
```

or run `hugo server` and open http://localhost:1313/python-dino-jump/

Pushing to `main` builds and deploys the site to GitHub Pages using `.github/workflows/hugo.yaml`.
