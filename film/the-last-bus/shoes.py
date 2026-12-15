"""Sami's red sneakers: the small action that opens and closes the film."""

from math import cos, exp, sin
from random import Random

from ink import (
    camera,
    clip,
    fill,
    glow,
    group,
    layer,
    lg,
    line,
    mix,
    oval,
    poly,
    rect,
    ring,
    setpiece,
    shape,
    smooth,
    stroke,
)


def sneaker(t=0, dark=False, wet=True, empty=False):
    rim = "ecaa75" if dark else "ffe0a1"
    ink = "0d1524"
    if empty:
        shape("M-68-69Q-44-103 32-74L58-95L86-96L82-40L24-19Z", "8a3633", ink, 2)
        oval(-14, -73, 46, 12, "2d1725")
        stroke("M-65-75Q-52-94 17-79L29-74", "f88645", 3)
    else:
        # Boot tongue, folded denim and seams.
        fill(
            "M-61-350H68L52-132L62-116L48-79L45-33H-46L-57-83L-45-118L-52-148Z",
            lg(-59, -130, 61, -127, "111d32", "263a50", "354457", "1e3147", "55707b"),
        )
        fill(
            "M-58-209L52-248L-20-221L-4-201L42-195L21-184L-26-173L-46-153L-5-154L51-139L-21-138L26-111L-43-119Z",
            "091b2d",
            0.74,
        )
        stroke("M-32-338L-27-232L-33-207L-22-183L-29-148L-23-100", "71919b", 2, 0.43)
        stroke("M54-235L48-141L57-117L42-93", "d79b65", 3.1, 0.82)
        fill("M-51-112L55-103L40-50L-45-52Z", "b5a385")
        for x in range(-35, 46, 6):
            line(x, -106, x - 6, -64, "6b6151", 2, 0.7)
        shape(
            "M-56-125Q-16-107 60-126L55-95Q27-84-53-96Z",
            lg(-52, -110, 58, -108, "203346", "486078", "536f84", "486176", "cc9261"),
            ink,
            2,
        )
        stroke("M-49-99Q24-90 53-99", "9eb0a8", 1.3, 0.65)
    fill("M-44-86L35-85L52-100L75-96L84-48L138-12L44 21L-62 25Z", "622529")
    stroke("M37-83L51-99L73-94L82-54L126-20", rim, 3)
    # Worn scarlet canvas, warm edge reflected in the station floor.
    shape(
        "M-71 50Q-82 30-66 1L-70-71Q-48-93 10-68L45-69L51-75Q93-26 118-16Q172-9 189 18L193 50Q105 80-71 50Z",
        lg(41, -93, 25, 64, "fd7541", "b43833", "841f30", "441b2a"),
        ink,
        2.5,
    )
    fill(
        "M-66-66Q-10-78 34-50L40 12L85-3L116 9Q44 22 32 30L-62 29Z",
        lg(-56, -50, 62, -2, "6d2631", "c53934", "d9432a"),
    )
    fill("M-60-68Q-44-74-29-66L-42 23L-68 25Z", "391a2a", 0.66)
    fill("M-52-74L-18-68L-12-32L52-16L32-48L47-59L106-10L65 3L24 7L-43 8Z", "de422f", 0.46)
    stroke("M-67-67Q-58-79-26-76L2-66L36-65", rim, 2)
    stroke("M-66-55Q-31-61-4-54L31-52L36-62M-55-60L-61 18L31 14L99-6", "ff9663", 1.25, 0.73)
    stroke("M-47-47L-53 20M-20-45L-18-49M24-40L28-35M55-17L63-10", "722233", 1.5)
    # A stitched star on each heel.
    oval(-8, -19, 25, 25, "762337")
    oval(-8, -20, 22, 22, lg(2, -42, -21, 2, "ffe4af", "bd997b"))
    ring(-8, -20, 18.6, 18.6, "94504a", 0.9)
    fill("M-8-36L-4-25L8-25L-2-18L1-6L-8-13L-18-6L-14-18L-24-25L-12-25Z", "71303a")
    shape(
        "M50-76Q76-46 132-19L112-2L85-3L30-58Z", lg(50, -66, 82, -9, "ca4133", "86222b"), "681d2e", 1.8
    )
    stroke("M34-53L85-6L106-4", "f98251", 1.4)
    for i, (x, y) in enumerate([(51, -58), (62, -44), (75, -32), (89, -21), (102, -12)]):
        oval(x, y, 7, 6.5, "3b1e29")
        ring(x, y, 6.5, 6, "df865e", 1.4)
        j = x + 13 + i * 1.4
        k = y - 18 + i * 2.3
        q = f"M{x} {y}Q{x + 5} {k - 4} {j} {k - 5}L{j + 10} {k - 1}"
        stroke(q, "59202b", 8)
        stroke(q, "ddb575", 6.2)
        stroke(q, rim, 1.9)
    # Vulcanized rubber.
    shape(
        "M111 11Q121-6 128-15Q155-19 183-1Q197 9 196 34L110 39Z",
        lg(168, -11, 158, 37, "ffdfac", "d4aa7d", "825351"),
        "6c3130",
        1.5,
    )
    stroke("M132-13Q174-10 183 4", rim, 3)
    fill("M125 6L135-9L164-4L144-3Z", "fff0b6", 0.5)
    shape(
        "M-71 12Q9 29 78 20Q172 17 197 17L199 48Q203 69 127 69L-62 60Q-76 52-71 12Z",
        lg(12, 19, 9, 64, "e8bb85", "ad7967", "896659", "3c333f"),
        ink,
        2.2,
    )
    stroke("M-69 20Q-14 35 193 24", "4b2833", 3.4)
    stroke("M-70 15Q0 30 194 18", rim, 1.6)
    fill("M-71 45Q8 57 74 51L198 44Q188 63 143 65L-64 61Z", "161a26", 0.88)
    for i in range(22):
        x = -64 + 11.8 * i
        y = 55 + 4 * sin(i * 0.21)
        with group(x, y, 1, -10):
            rect(0, -3, 8, 8, "28212a", r=1)
    for i in range(10):
        line(108 + 9 * i, 32, 110 + 9 * i, 43, "58413b", 1.2, 0.65)
    if empty:
        # In the morning the knot has been undone, both laces on the floor.
        for d in [
            "M48-64C2-49 41 31 52 56C56 62 82 58 105 68Q135 80 75 91L-32 89Q-58 93-142 81",
            "M59-64C93-49 57 17 68 53C75 66 115 55 139 76Q172 94 186 83",
        ]:
            stroke(d, "53202c", 7)
            stroke(d, "ffcc79", 4.7)
            stroke(d, "ffe5a1", 1.5)
        line(-136, 82, -148, 80, "924831", 5)
    else:
        # Bow knot lags the foot; the tips catch up with the swing.
        with group(59, -68, 1, 3 * sin(t * 4)):
            bow = "M0 0C-33-27-54-21-41-11Q-28-3 0 0Q45-50 49-30Q49-20 2 1"
            stroke(bow, "5e2729", 8)
            stroke(bow, "e5ae64", 5.5)
            stroke(bow, "ffdf9f", 1.7)
            for n in range(2):
                v = (6 if not n else 11) * sin(4.2 * t + 0.35 * n)
                p = f"M0 0 C{-32 if n else 8} 3 {-30 + v if n else 14 + v} 24 {-29 + v if n else 9 + v} {65 if n else 96}"
                stroke(p, "471d2b", 6.3)
                stroke(p, "e4ae6e", 4.2)
                stroke(p, "ffd087", 1.4)
                x, y = (-29 + v, 65) if n else (9 + v, 96)
                line(x, y, x + 2, y + 7, "835441", 4)
            rect(-6, -4, 12, 11, "ffc171", r=4)
    if wet:
        for x, y, r in [
            (-36, -35, 2.6),
            (-33, -30, 1),
            (-57, 9, 2),
            (-13, -46, 2),
            (165, 6, 3),
            (130, 14, 2),
            (138, 10, 1.9),
            (35, -16, 1.8),
            (20, 19, 2.3),
        ]:
            oval(x, y, r, r * 1.24, "141f33", 0.64)
            oval(x + 0.36 * r, y - 0.53 * r, r * 0.54, r * 0.29, "fff5c7", 0.9)
        for x, y in [(74, 65), (81, 63), (-37, 60), (157, 63), (184, 55)]:
            oval(x, y, 2, 3.2, "88b9bf")
            oval(x + 0.3, y - 0.7, 1.2, 1.7, "ecfeff")
    if dark:
        fill("M-69-72L37-71L67-97L73-54L125-18L170-6L198 17L197 51L170 66L-67 60Z", "071d32", 0.46)


def shoes_bg():
    rect(-100, -100, 1800, 1000, lg(0, -50, 0, 800, "0d1a2a", "334252", "0b1624", "172a3b"))
    rect(-50, -100, 1700, 370, lg(0, 0, 1340, 0, "081523", "172635", "233e4d", "a67555"))
    for i in range(12):
        y = 12 + i * 29
        line(0, y, 1600, y - 61, "010b19", 9)
        line(0, y + 7, 1600, y - 54, "ffcb87", 1, 0.3)
    for x in (182, 1390):
        fill(
            poly([(x, 145), (x + 64, 157), (x + 38, 570), (x + 28, 591), (x - 65, 596)]),
            lg(x - 49, 0, x + 34, 0, "0a1220", "213647", "07101c"),
        )
        line(x + 61, 172, x + 33, 573, "c2af84", 4, 0.3)
    rect(-30, 512, 1700, 400, lg(0, 375, 0, 856, "0e1c27", "365264", "213746", "314c61"))
    for x, rx, col in ((1330, 342, "ff952c"), (1240, 220, "ffa349"), (98, 370, "308cac")):
        glow(x, 625, rx, col, 0.7, 380)
    rng = Random(70)
    for i in range(750):
        y = rng.uniform(530, 805)
        x = rng.uniform(0, 1630)
        a = 0.06 + 0.24 * rng.random()
        col = "ffbb73" if x > 1120 and i % 3 else ("9adee9" if x < 330 and i % 3 else "071426")
        line(x, y, x + rng.uniform(4, 97), y + rng.uniform(-2, 0), col, rng.uniform(0.5, 3), a)
    for j in range(-3, 5):
        x = 739 + j * 360
        line(x, 830, 646 + (x - 646) * 0.63, 511, "0c1726", 4, 0.81)
    for y in (574, 791):
        line(-12, y, 1671, y - 57, "061524", 5, 0.8)
    glow(1540, 180, 530, "e69950", 0.45)
    glow(226, 241, 455, "276386", 0.3)
    # Duffle and tags, right of frame.
    shape(
        "M1323 598L1310 396Q1315 322 1379 321L1554 300Q1648 302 1657 401L1643 602L1492 635Z",
        lg(1320, 305, 1430, 592, "72513e", "624336", "2a2530", "131724"),
        "0b1422",
        5,
    )
    stroke("M1390 330Q1380 158 1480 186Q1550 210 1532 305M1348 330Q1351 170 1459 187", "2e2429", 26)
    stroke("M1351 309Q1355 178 1456 179", "a0794d", 5)
    stroke("M1423 322L1541 310L1496 343L1353 372", "ad7450", 3)
    stroke("M1379 327Q1403 341 1390 389", "ba8d68", 3)
    with group(1392, 387, 1, 8):
        fill("M-22 10L-11-9H13L26 10V98H-22Z", "97775f")
        oval(1, 1, 4, 4, "412f30")
        for y in (40, 51, 62, 73):
            line(-12, y, 13, y, "233043", 3, 0.55)


def legs(t, stop=0):
    for n, (x, y, s, phase) in enumerate([(532, 405, 1.42, 0.8), (786, 451, 1.67, 0)]):
        # The ankle follows a pendulum whose pivot is the knee.
        angle = (8.2 if n == 1 else -3) + sin(2.65 * t + phase) * (4.9 if n else 2.9) * (1 - stop)
        with group(x, y - 350, s, angle), group(0, 350 / s):
            sneaker(t + phase, not n)


def shoes(t, end=False):
    lock = smooth(t, 0.1, 2.6) if end else smooth(t, 2, 4) * 0.56
    speed = 1.42 if end else mix(1.33, 1.01, smooth(t, -0.5, 5.3))
    with camera(790 - 46 * smooth(t, 0, 6), 459 - 55 * smooth(t, 0, 6), speed, -1.1):
        setpiece(shoes_bg)
        with clip((-30, 572, 1700, 380)), layer(0.22, 5), group(0, 1282, 1, sy=-0.94):
            legs(t, lock)
        glow(1500 - 200 * cos(t), 652, 370, "ec8e4b", 0.45, 80)
        for i, sec in enumerate((0.29, 1.04, 1.74, 2.46, 3.9, 5.34, 6.24)):
            x, y = (945 + 13 * sin(3 * i), 708 + 9 * cos(i * 7)) if i % 3 else (595, 636)
            u = t - sec
            if 0 < u < 1.52:
                for n in range(3):
                    r = 124 * (1 - exp(-1.8 * u)) - n * 16
                    if r > 0:
                        ring(
                            x,
                            y,
                            r,
                            r * 0.157,
                            "c1eef4" if i % 3 == 0 else "f6ce95",
                            2 - n * 0.4,
                            0.62 * (1 - u / 1.52),
                        )
                for j in range(4):
                    b = u * 3.6
                    if b < 1:
                        oval(x + (j - 1.45) * 27 * b, y - 103 * b * (1 - b), 1.7, 2.7, "ffd6ad", 0.97)
            if -0.31 < u < 0:
                v = (u / 0.31 + 1) ** 2
                oval(x, y - 135 * (1 - v), 2.65, 7 + 5 * v, "d8f1f3", 0.8)
        legs(t, lock)
        if end:
            glow(400 + 230 * t, 430, 620, "ffae60", 0.42, 600)
        else:
            glow(1264 - 67 * t, 626, 370, "ec8c57", 0.23, 104)
        # Low foreground shadow and edge of out-of-focus floor.
        rect(-100, 725, 2040, 208, lg(0, 726, 0, 901, "01091600", "031322a8"))
