"""Cover art. Keep the title live on the page at all sizes."""

from random import Random

from ink import canvas, finish, glow, group, layer, lg, oval, rect
from poster import export

from .cast import Acting, boy, dad
from .home import chair_back, interior, piano_lid, score_paper
from .light import dust, flare


def family(t=12.42):
    interior(t, -154, 1.63, 5)
    r = Random(273)
    for i in range(37):
        x = r.uniform(-60, 1540)
        y = r.uniform(-80, 454)
        radius = r.uniform(8, 39)
        oval(
            x,
            y,
            radius,
            radius,
            r.choice(["febf64", "ffe5bf", "dc8356", "73cef0"]),
            r.uniform(0.05, 0.23),
            2,
        )
    glow(1395, 97, 657, "ff8842", 0.48)
    with group(1579, 126, -0.779, sy=0.779):
        chair_back()
        dad(t, Acting(0.81, 0.48, 1, 7, 0.21, 0.93, 0.32, 1, 0.07, 20), (0.13, 0.11), blue=0.26)
    glow(1320, 359, 496, "ffad58", 0.18)
    flare(1115, 127, 437, 0.49)
    with group(723, 241, 0.993):
        boy(t, Acting(0.79, -0.59, 1, -9, 0.24, 0.57, 0.24, 2, 0.12, 34), (0.02, 0.21), blue=0.32)
    with layer(blur=4):
        piano_lid(t, -100, 714, 1.14)
        with group(1324, 724, 1.26, -4):
            score_paper(t)
    dust(t, 153)
    glow(916, 650, 460, "ffac4b", 0.24)
    rect(0, 0, 1600, 800, lg(120, 0, 165, 772, "04132357", "07142100", "0a0d1c00", "04152a9f"))
    rect(
        0,
        0,
        1600,
        800,
        lg(
            0,
            393,
            1620,
            371,
            "071625ed",
            "0a192bd1",
            "0f1a2f16",
            "1b152500",
            "25122500",
            stops=[0, 0.24, 0.53, 0.62, 1],
        ),
    )
    dust(t, 44, 65)


def main():
    surf = canvas(2560)
    family()
    finish(12.42, 0.11)
    export(surf, "play-it-twice-poster", 2240)


if __name__ == "__main__":
    main()
