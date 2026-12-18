"""Draw the Dino Run sprites as pixel art, doubled in size, in three looks:
classic (grey on white), classic night (light grey on dark) and colour.

Usage: python make_sprites.py <images folder>
"""
import os, sys
os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame

OUT = sys.argv[1] if len(sys.argv) > 1 else "images"
os.makedirs(OUT, exist_ok=True)
pygame.init()

# ---------- the shapes ----------
# X body  S shading  B belly  e eye white  p pupil  f flower  w cloud fill  k beak/outline
DINO_TOP = [
    "............XXXXXXXX..",
    "...........XXXXXXXXXX.",
    "...........XXepXXXXXX.",
    "...........XXppXXXXXX.",
    "...........XXXXXXXXXX.",
    "...........XXXXXXXXXX.",
    "...........XXXXX......",
    "...........XXXXXXXX...",
    "X.........XXXXX.......",
    "X........SXXXXX.......",
    "XX.....SSXXXXBXXX.....",
    "XXX...SSXXXXBBX.X.....",
    "XXXX.SSXXXXBBBX.......",
    "XXXXXSXXXXXBBBX.......",
    ".XXXXXXXXXXBBBX.......",
    "..XXXXXXXXXBBX........",
    "...XXXXXXXXXXX........",
    "....XXXXXXXXX.........",
    ".....XXXXXXX..........",
]
LEGS = {
    "stand": ["......XX..XX..........",
              "......X....X..........",
              "......X....X..........",
              "......XX...XX........."],
    "run1": ["......XX..XX..........",
             "......XXX..X..........",
             "...........X..........",
             "...........XX........."],
    "run2": ["......XX..XX..........",
             "......X...XXX.........",
             "......X...............",
             "......XX.............."],
}
DEAD_TOP = [r for r in DINO_TOP]
DEAD_TOP[1] = "...........XepeXXXXXX."
DEAD_TOP[2] = "...........XXpXXXXXXX."
DEAD_TOP[3] = "...........XepeXXXXXX."
DEAD_TOP[6] = "...........XXXXXX....."
DEAD_TOP[7] = "...........XXXXXXXXX.."

DUCK1 = [
    "...................XXXXXXXXX..",
    "X........SSSXXXXXXXXXepXXXXXX.",
    "XXX...SSSXXXXXXXXXXXXppXXXXXX.",
    ".XXXXXXXXXXXXXXXXXXXXXXXXXXXX.",
    "..XXXXXXXXXXXXBBBBXXXXX.......",
    "...XXXXXXXXXXBBBBBXXXXXXXX....",
    "....XXXXXXXXXXBBBXXXX.........",
    ".....XXXXXXXXXXXXX.X..........",
    "......XXXXXXXXXX..............",
    "......XX....XX................",
    "......XXX....X................",
    ".............XX...............",
]
DUCK2 = DUCK1[:9] + [
    "......XX....XX................",
    "......X....XXX................",
    "......XX......................",
]

CACTUS_SMALL = [
    "...XfX...",
    "...XXX...",
    "X..XSX...",
    "X..XSX..X",
    "X..XSX..X",
    "XX.XSX..X",
    ".XXXSX.XX",
    "...XSXXX.",
    "...XSX...",
    "...XSX...",
    "...XSX...",
    "...XSX...",
    "...XSX...",
    "...XSX...",
    "...XSX...",
    "...XSX...",
    "...XSX...",
    "...XXX...",
]
CACTUS_BIG = [
    ".....XXX.....",
    "....XXfXX....",
    "....XXSXX....",
    "....XXSXX....",
    "X...XXSXX....",
    "XX..XXSXX...X",
    "XX..XXSXX..XX",
    "XX..XXSXX..XX",
    "XX..XXSXX..XX",
    "XX..XXSXX..XX",
    "XXX.XXSXX..XX",
    ".XXXXXSXX.XXX",
    "..XXXXSXXXXX.",
    "....XXSXXXX..",
    "....XXSXX....",
    "....XXSXX....",
    "....XXSXX....",
    "....XXSXX....",
    "....XXSXX....",
    "....XXSXX....",
    "....XXSXX....",
    "....XXSXX....",
    "....XXSXX....",
    "....XXSXX....",
    "....XXXXX....",
]
BIRD_BODY = [
    "....XX.................",
    "...XepX................",
    "..XXXXXX...............",
    "kkkXXXXXXXXXXXXXXX.....",
    "...XXXXXXXBBBBXXXXXXXXX",
    ".....XXXXXBBBXXXXXXX...",
    ".......XXXXXXXXX.......",
]
BIRD1 = [
    ".........X.............",
    ".........XX............",
    ".........XXX...........",
    ".........XXXX..........",
    ".........XSSXX.........",
    ".........XSSSXX........",
    ".........XXSSSXX.......",
] + BIRD_BODY + [
    "......................."] * 3
BIRD2 = [
    "......................."] * 7 + BIRD_BODY[:6] + [
    "........XXXSSSXXXX.....",
    "..........XSSSXX.......",
    "..........XSSX.........",
    "..........XXX..........",
]
CLOUD = [
    ".........XXXXXX........",
    ".......XXwwwwwwXX......",
    "....XXXwwwwwwwwwwX.....",
    "...XwwwwwwwwwwwwwwXXX..",
    ".XXwwwwwwwwwwwwwwwwwwX.",
    "XXXXXXXXXXXXXXXXXXXXXXX",
]
MOON = [
    "...XXXX...",
    ".XXXXX....",
    ".XXXX.....",
    "XXXX......",
    "XXXX......",
    "XXXX......",
    "XXXX......",
    ".XXXX.....",
    ".XXXXX....",
    "...XXXX...",
]

# ---------- the colours ----------
GREY = (83, 83, 83)
WHITE = (247, 247, 247)
LIGHT = (172, 172, 172)
DARK = (32, 33, 36)


def classic(day):
    body = GREY if day else LIGHT
    back = WHITE if day else DARK
    return {"X": body, "S": body, "B": body, "f": body, "k": body, "p": body, "e": back, "w": back}


COLOUR = {
    "dino": {"X": (70, 160, 70), "S": (40, 115, 50), "B": (170, 220, 120), "e": (255, 255, 255), "p": (20, 20, 20)},
    "cactus": {"X": (60, 150, 70), "S": (35, 110, 55), "f": (255, 110, 170)},
    "bird": {"X": (150, 95, 200), "S": (110, 60, 160), "B": (230, 180, 120), "e": (255, 255, 255),
             "p": (20, 20, 20), "k": (255, 170, 40)},
    "cloud": {"X": (190, 210, 235), "w": (255, 255, 255)},
    "moon": {"X": (255, 240, 170)},
}


def render(rows, palette):
    w = len(rows[0])
    for r in rows:
        assert len(r) == w, (len(r), w, r)
    s = pygame.Surface((w, len(rows)), pygame.SRCALPHA)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != ".":
                s.set_at((x, y), palette[ch])
    return pygame.transform.scale(s, (w * 2, len(rows) * 2))


SPRITES = {
    "dino_run1": ("dino", DINO_TOP + LEGS["run1"]),
    "dino_run2": ("dino", DINO_TOP + LEGS["run2"]),
    "dino_jump": ("dino", DINO_TOP + LEGS["stand"]),
    "dino_dead": ("dino", DEAD_TOP + LEGS["stand"]),
    "dino_duck1": ("dino", DUCK1),
    "dino_duck2": ("dino", DUCK2),
    "cactus_small": ("cactus", CACTUS_SMALL),
    "cactus_big": ("cactus", CACTUS_BIG),
    "bird1": ("bird", BIRD1),
    "bird2": ("bird", BIRD2),
    "cloud": ("cloud", CLOUD),
    "moon": ("moon", MOON),
}

for name, (kind, rows) in SPRITES.items():
    pygame.image.save(render(rows, classic(True)), os.path.join(OUT, name + ".png"))
    pygame.image.save(render(rows, classic(False)), os.path.join(OUT, "night_" + name + ".png"))
    pygame.image.save(render(rows, COLOUR[kind]), os.path.join(OUT, "colour_" + name + ".png"))
print("ok")
