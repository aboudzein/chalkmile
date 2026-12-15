from functools import lru_cache
from math import cos, sin
from random import Random

from ink import (
    H,
    W,
    clip,
    fill,
    glow,
    group,
    layer,
    lg,
    line,
    oval,
    poly,
    rect,
    ring,
    setpiece,
    star,
    stroke,
)


@lru_cache(16)
def particles(n, seed):
    r = Random(seed)
    return [
        (r.random() * 2030, r.random() * 1060, r.uniform(0.68, 1.4), r.random(), r.uniform(-0.15, 0.15))
        for i in range(n)
    ]


def rain(t, n=450, near=1, a=0.5, seed=44, floor=800):
    # World-space gusts, diagonal drift and two depths of shutter streaks.
    speed = 790 * near
    for X, Y, f, v, angle in particles(n, seed):
        q = Y + t * speed * f
        y = q % 1060 - 115
        if y > floor:
            continue
        x = (X - q * (0.13 + angle * 0.5) + 11 * sin(t * 1.9)) % 1920 - 146
        if x < -10 or x > 1620:
            continue
        length = (14 + v * 27) * near
        k = 0.13 + angle * 0.5 - 0.028 * cos(t * 1.9)
        line(
            x, y, x + length * k, y - length, "ddf3ec", near * (0.55 + v * 0.99), a * (0.19 + 0.64 * v)
        )


def ripples(t, count=164, y0=571, y1=800, seed=23):
    rng = Random(seed)
    for i in range(count):
        x = rng.uniform(-30, 1630)
        y = rng.uniform(y0, y1)
        p = (t * rng.uniform(1, 2.15) + rng.random()) % 1
        scale = (y - y0) / (y1 - y0) * 0.78 + 0.45
        r = scale * (1 + 26 * (1 - (1 - p) ** 2))
        ring(x, y, r, r * 0.14, "d2f0ed", 0.92, (1 - p) ** 2 * 0.42)
        if p < 0.22:
            line(x, y, x - 2, y - 5 * scale, "d1eae5", 1.4, 0.59)
            line(x + 2, y, x + 6, y - 5 * scale, "f5fddc", 1, 0.38)


def window_water(t, count=265, seed=987, opacity=0.5):
    for xx, y0, k, v, b in particles(count, seed):
        if xx > 1610:
            continue
        radius = 1.3 + v * 2.4
        y = y0
        moving = v > 0.822
        if moving:
            tt = t + xx
            speed = 79 * k
            y = (y0 + tt * speed + 17 * sin(tt * 3.8)) % 1090 - 89
            if y > 1010:
                continue
            xx += 4 * sin(y * 0.021)
            thick = 2.8 + v * 1.7
            line(xx - 1, y, xx - 1.1, y - radius * 11, "80bec4", thick, 0.15 * opacity)
            line(xx - 2, y, xx - 2.1, y - radius * 5, "f5cfab", 1, 0.33 * opacity)
        elif y > 800:
            continue
        oval(xx, y, radius, radius * (1.68 if moving else 1.12), "041827", opacity * 0.7)
        oval(xx + 0.1 * radius, y + 0.4 * radius, radius * 0.88, radius * 0.65, "9ac2cc", opacity * 0.6)
        oval(xx + 0.22 * radius, y + 0.7 * radius, radius * 0.55, radius * 0.21, "fffbd8", opacity)


def skyline():
    rng = Random(4)
    rect(0, 0, W, H, lg(0, 0, 0, 735, "071325", "22415a", "5f8286", "1c4051", "142235"))
    # Low swells of fog and soft broken clouds.
    for _ in range(45):
        x = rng.randrange(1760)
        y = rng.uniform(10, 300)
        glow(x, y, rng.uniform(150, 570), "a0c6ce", rng.uniform(0.015, 0.12), rng.uniform(22, 66))
    for row in range(3):
        x = -120
        while x < 1630:
            w = rng.randint(48, 154)
            top = rng.randint(165, 365) + row * 54
            if 560 < x < 810:
                top -= 116
            primary = ["345563", "213e50", "122b3d"][row]
            edge = ["2c4d61", "1c354b", "0b2034"][row]
            rect(x, top, w, 630 - top, primary)
            fill(poly([(x + w - 18, top), (x + w, top - 5), (x + w, 623), (x + w - 18, 623)]), edge)
            if rng.random() < 0.45:
                rect(x + w * 0.25, top - 14, w * 0.39, 14, edge)
            if rng.random() < 0.38:
                line(x + w * 0.56, top, x + w * 0.56, top - 51, edge, 2)
                oval(x + w * 0.56, top - 51, 2, 2, "f47b5a", 0.7)
            for py in range(top + 13, 555, 25):
                for px in range(round(x + 7), round(x + w - 29), 18):
                    col = (
                        rng.choice(["ffab6b", "ffcc86", "86c8d0", "ffdfac"])
                        if rng.random() < 0.24
                        else edge
                    )
                    rect(px, py, 10, 12, col, rng.uniform(0.22, 0.68))
                    if rng.random() < 0.32:
                        line(px, py + 6, px + 10, py + 6, edge, 2)
            x += w - 1
    rect(0, 254, 1600, 378, lg(0, 254, 0, 610, "31556500", "5c9fa355", "466678aa", "162738c8"))
    for i in range(52):
        x = rng.uniform(0, 1600)
        y = rng.uniform(359, 532)
        color = rng.choice(["f69c5f", "f5d599", "e47e35", "61c8d3", "78b1c4"])
        star(x, y, rng.uniform(9, 48), color, rng.uniform(0.22, 0.85))


def blurred_city():
    r = Random(11)
    with layer(7):
        setpiece(skyline)
        rect(-20, -20, 1640, 93, "0c1a2c")
        for x, y, scale in ((176, 150, 1), (510, 316, 0.75), (931, 269, 0.82), (1410, 82, 1.2)):
            line(x, y, x, 704, "101d31", 11 * scale)
            line(x - 12, y - 3, x + 103 * scale, y - 4, "0b1d2b", 17 * scale)
            glow(x + 66 * scale, y, 220 * scale, "ff9635", 0.97)
            rect(x + 48 * scale, y, 48 * scale, 11 * scale, "fff5c9", r=4)
    for _ in range(96):
        x = r.uniform(0, 1600)
        y = r.uniform(141, 674)
        size = r.uniform(3, 21)
        col = r.choice(["ffd07b", "ffb967", "f06f40", "80e4ee"])
        glow(x, y, size * 5, col, r.uniform(0.12, 0.44))
        oval(x, y, size, size, col, r.uniform(0.1, 0.37))
    for x, y, z in ((221, 162, 27), (550, 318, 18), (982, 264, 22), (1479, 81, 19)):
        glow(x, y, 135, "ffc876", 0.85)
        oval(x, y, z, z, "fff9d5", 0.73, 3)
        glow(x, y, 280, "ffd597", 0.44, 6)


def inside_still():
    setpiece(blurred_city)
    rect(0, 0, W, H, lg(0, 0, 0, 800, "0d1a3160", "37657535", "34637954", "102535c4"))
    with layer(4.5):
        for x in (-12, 360, 831, 1274, 1581):
            rect(x, 0, 45, 800, "0c1a27")
            rect(x + 40, 0, 7, 800, "6c8982")
        rect(-13, 63, 1650, 32, "0a192a")
        rect(-13, 490, 1650, 28, "142430")
        rect(-13, 490, 1650, 5, "78958b")
        rect(-25, 525, 1650, 300, lg(0, 528, 0, 844, "0e2533", "594336", "071823"))
        for n in range(6):
            y = 597 + n * 41
            rect(-18, y, 1660, 31, lg(0, y, 0, y + 32, "bc7743", "724635", "2b2631"))
        for x in (62, 862, 1512):
            rect(x, 573, 31, 241, "0f1e2e", r=5)
        rect(-2, -4, 1604, 42, "101a2c")
    fill("M432 98L813 98L543 494H418Z", lg(745, 104, 535, 502, "f8d49714", "e4f6ce00"))
    glow(1332, 83, 400, "fb8646", 0.36)


def waiting_room(t, light=0):
    # Seen from the platform; blurred traffic moves behind the glass.
    setpiece(inside_still)
    with clip((0, 96, 1600, 394)):
        for i in range(3):
            x = (t * (237 + 53 * i) + i * 760) % 2200 - 235
            y = 413 - 74 * i
            glow(x, y, 119, "fda260", 0.55)
            oval(x, y, 12, 11, "ffcc67", 0.32, 4)
            glow(x + 42, y - 3, 96, "ffb65d", 0.69)
        rain(t, 190, 0.86, 0.24, 38)
        window_water(t, 314, 682, 0.46)
    if light:
        x = 1210 + sin(t * 1.25) * 201
        glow(x, 370, 581, "ffb057", light * 0.95)
        glow(x, 390, 700, "ffdf88", light * 0.58, 85)
    glow(412 + sin(t * 0.7) * 20, 43, 510, "3586a1", 0.19)


def office_bg():
    rng = Random(25)
    rect(0, 0, W, H, lg(0, 0, 0, 780, "050f20", "1d3041", "243d4b", "031428"))
    with layer(3):
        for x in range(92, 1580, 336):
            rect(x, 86, 230, 486, "30536a")
            for j in range(34):
                y = rng.randrange(112, 563)
                xx = rng.randrange(x + 5, x + 218)
                rect(
                    xx,
                    y,
                    rng.randrange(7, 15),
                    12,
                    rng.choice(["ffd28e", "478ba5", "223148"]),
                    rng.uniform(0.11, 0.63),
                )
            for i in range(18):
                rect(x, 122 + i * 19, 230, 10, "0d283d", 0.79)
        for x in (39, 752, 1463):
            rect(x, 0, 142, 727, "102037")
            rect(x, 0, 8, 683, "81503c")
            glow(x + 35, 197, 210, "ff9a4a", 0.78)
            rect(x + 26, 111, 16, 152, "ffda94", r=6)
            glow(x + 36, 158, 147, "ffdf9f", 0.52, 281)
        rect(-22, 469, 1660, 343, "081726")
        for i in range(6):
            x = i * 290 - 38
            y = 433 + rng.randrange(-30, 37)
            rect(x, y, 241, 142, "102933", r=12)
            rect(x + 10, y + 12, 219, 116, lg(x, y + 10, x, y + 139, "2d6071", "338293"))
            for n in range(7):
                rect(x + 37, y + 25 + n * 10, rng.randrange(51, 155), 6, "ade3da", 0.55)
            if i % 2:
                oval(x - 38, y - 13, 43, 53, "112033")
                oval(x - 38, y + 148, 106, 132, "0a1725")
        rect(-26, 646, 1721, 180, "091321")
    for x, y, r in (
        (325, 145, 29),
        (1470, 334, 68),
        (435, 522, 45),
        (1062, 413, 36),
        (135, 432, 24),
        (1320, 219, 36),
    ):
        glow(x, y, r * 4, "ec994c", 0.49)
        oval(x, y, r * 0.66, r * 0.66, "ffce7a", 0.38, 4)
    glow(289, 466, 530, "38b3c9", 0.24)


def office(t, bright=0.5):
    setpiece(office_bg)
    glow(215, 622, 610, "4ccdcd", 0.25 + bright * 0.18)
    glow(1400, 116, 320, "ff9a4a", 0.52)
    for x, y, k, v, _ in particles(29, 44):
        x = (x - 6 * t * k) % 1600
        y = (y - 4 * t + 19 * sin(t * 0.5 + v * 11)) % 800
        oval(x, y, 2 * v, 2 * v, "fff1b3", 0.34 * v)


def monitor(x=0):
    with group(x):
        with layer(blur=5):
            fill(
                "M-96 246L356 336Q388 342 376 398L300 923H-70Z",
                lg(333, 356, 70, 780, "122437", "06101c"),
            )
            stroke("M-13 268L350 340Q377 342 375 371L311 827", "507482", 7)
            fill("M-96 379L271 411L202 921H-70Z", "0a1320")
            rect(300, 422, 17, 14, "58bdcd")
        glow(368, 424, 120, "6bccd3", 0.29)
