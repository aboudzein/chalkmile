"""Drifting light, dust, the storm and breath in cold air. No looped frames."""

from math import cos, sin
from random import Random

from ink import bell, glow, group, lg, line, oval, rect, smooth


def dust(t, density=58, offset=0):
    rng = Random(782)
    for i in range(density):
        r = rng.uniform(0.78, 3.8)
        x = (rng.uniform(0, 1730) + r * 5 * sin(t * 0.71 + i) + t * 1.4 * r + offset) % 1730 - 65
        y = (rng.uniform(0, 900) + r * 7 * cos(t * 0.51 + 2 * i) - t * 5 * r) % 900 - 50
        a = (0.64 + 0.35 * sin(t * 1.31 + i)) * (0.05 + 0.42 * bell(x, 721, 559))
        oval(x, y, r, r, "ffeaac", a, r * 0.48)


def snow(t, near=False, wind=1, amount=1):
    r = Random(267 + near)
    for i in range(int(amount * (42 if near else 274))):
        scale = r.uniform(1.1, 2.6) if near else r.uniform(0.19, 0.99)
        u = t * scale
        k = r.uniform(92, 213)
        x = (
            r.uniform(0, 1850)
            + wind * (83 * u + 38 * sin(t * 0.97 + i) * scale)
            + 41 * sin(u * 2.51 + i)
            + 29 * cos(1.8 * t + i)
        ) % 1850 - 125
        y = (r.uniform(0, 1040) + k * u + 19 * cos(u * 4.2 + i)) % 1040 - 110
        radius = r.uniform(1.6, 4.4) * scale
        a = (0.62 + 0.34 * cos(2.4 * u + i)) * (0.41 if near else 0.84)
        if near:
            oval(x, y, radius * 1.08, radius * 1.3, "f6fbff", a, radius * 0.63)
        else:
            line(
                x,
                y,
                x + 1.8 * scale * wind,
                y + scale * k * 0.018,
                "f4fbff",
                radius * 1.81,
                a,
                0.5 if radius > 2 else 0,
            )


def breath(t, x, y, beats, direction=1, strength=1):
    for start in beats:
        elapsed = t - start
        if not 0 < elapsed < 1.43:
            continue
        with group(x, y, direction, sy=1):
            for i in range(6):
                u = elapsed - 0.047 * i
                if u <= 0:
                    continue
                r = 14 + 67 * u + 7 * sin(i)
                a = 0.092 * smooth(u, 0, 0.17) * (1 - smooth(u, 0.22, 1.11)) * strength
                oval(
                    22 + u * (120 + i * 32),
                    7 + 0.15 * i - 91 * u * u + u * 34 * sin(i),
                    r * 1.45,
                    r * 0.86,
                    "c6effa",
                    a,
                    r * 0.42,
                )


def winter_light(t=0):
    rect(0, 0, 1600, 800, lg(267, 62, 1490, 519, "0c376c", "0e3661", "241233"), 0.119)
    glow(128, 76, 656, "8fe5ff", 0.21)
    glow(1430, 252, 701, "ffac53", 0.26 + 0.014 * sin(t * 4))


def pool(x, y, r, a=0.3):
    glow(x, y, r, "ffaf4f", a)
    glow(x, y, r * 0.34, "ffcb79", 0.45 * a)
    glow(x, y, r * 0.48, "ffc880", 0.47 * a, 5)
    glow(x, y, r * 0.69, "ff9858", 0.19 * a, 13)


def flare(x, y, r, a):
    pool(x, y, r, a)
    for i, c in enumerate(["be8c59", "ce7146", "914755", "449aab", "f39d48"]):
        u = 0.7 + 0.27 * i
        rr = r * (0.016 + i * 0.022)
        oval(x + (800 - x) * u, y + (400 - y) * u, rr, rr, c, a * 0.11, 3)
