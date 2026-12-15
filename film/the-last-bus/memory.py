"""The room they expected to see at dinner."""

from math import cos, pi, sin
from random import Random

from ink import (
    H,
    W,
    bell,
    bitmap,
    camera,
    clip,
    fill,
    glow,
    group,
    lg,
    line,
    north,
    outline,
    oval,
    poly,
    rect,
    ring,
    setpiece,
    shape,
    star,
    still,
    stroke,
    text,
)
from rain import rain, ripples, window_water


def drawing():
    # A well-used piece of paper, a sun and a crayon family.
    rng = Random(131)

    def scribble(p, col, w=3, loop=False):
        for i in range(3):
            pts = [(x + rng.uniform(-1.8, 1.8), y + rng.uniform(-1.9, 1.9)) for x, y in p]
            stroke(poly(pts, loop), col, w * rng.uniform(0.49, 1.13), 0.62)

    fill("M2 6H221V174L209 184L2 183Z", "362d33", 0.41, 4)
    fill("M0 0L217 0L218 158L203 178H0Z", lg(0, 0, 217, 165, "ffdf94", "ffeac3", "dbb58c"))
    fill("M218 158L203 157L202 178Z", "fff3d2")
    scribble([(5, 163), (27, 160), (108, 159), (183, 153), (210, 159)], "6e9461", 5)
    oval(180, 31, 14, 14, "ffd551")
    for i in range(11):
        x = cos(i * pi / 5.5)
        y = sin(i * pi / 5.5)
        scribble([(180 + 18 * x, 31 + 18 * y), (180 + 27 * x, 31 + 27 * y)], "eda234", 2.8)
    scribble([(10, 41), (20, 32), (45, 35), (58, 29), (90, 30)], "6eacb6", 4)
    scribble([(14, 114), (41, 81), (71, 111), (69, 154), (16, 154)], "967560", 3, True)
    scribble(
        [
            (11, 112),
            (43, 78),
            (73, 111),
            (18, 111),
            (40, 86),
            (64, 108),
            (29, 104),
            (40, 92),
            (56, 103),
            (33, 103),
        ],
        "cc5b42",
    )
    scribble([(39, 155), (39, 131), (51, 129), (52, 155)], "8b5c40")
    scribble([(25, 126), (32, 124), (31, 132), (25, 132)], "65a1b2", 2, True)
    for x, y, f, color in [
        (91, 103, 0.74, "c48325"),
        (128, 77, 1, "327981"),
        (169, 114, 0.59, "cc6857"),
    ]:
        with group(x, y, f):
            oval(0, 0, 14, 13, "efb479")
            scribble(
                [(14 * cos(j * pi / 6), 14 * sin(j * pi / 6)) for j in range(12)], "8f5d45", 2, True
            )
            scribble(
                [
                    (-13, 1),
                    (-14, -12),
                    (-8, -18),
                    (2, -15),
                    (5, -18),
                    (14, -9),
                    (14, -1),
                    (7, -10),
                    (-13, -8),
                ],
                "57312d",
                3,
            )
            for dx in (-6, 5):
                oval(dx, -1, 1.7, 1.9, "53332b")
            scribble([(-4, 5), (0, 7), (4, 4)], "c46848", 1.4)
            scribble([(-4, 14), (-13, 50), (15, 50), (4, 15)], color, 3, True)
            scribble([(-5, 21), (6, 25), (-9, 30), (10, 33), (-9, 38), (12, 43), (-10, 44)], color, 6)
            scribble([(-6, 49), (-7, 74), (-13, 73)], "543737")
            scribble([(9, 49), (9, 73), (16, 72)], "543737")
    scribble(
        [(77, 132), (90, 118), (104, 129), (127, 101), (151, 132), (170, 125), (181, 116)], "936248", 2
    )
    # Child's signature.
    with group(9, 6, 0.8, -3):
        scribble([(13, 1), (3, 2), (0, 8), (13, 13), (9, 20), (0, 19)], "595b95", 2)
        scribble([(16, 19), (23, 1), (29, 19), (25, 12), (19, 12)], "595b95", 2)
        scribble([(35, 19), (35, 2), (43, 13), (49, 3), (50, 21)], "595b95", 2)
        scribble([(56, 3), (57, 21)], "595b95", 2)
    line(1, 89, 217, 89, "7e6b57", 1, 0.27)
    oval(116, 8, 17, 17, "1d1726", 0.56, 3)
    oval(113, 4, 15, 15, lg(112, -8, 110, 20, "f8754d", "902b2d", "451a2a"))
    oval(107, -2, 6, 3, "ffa573", 0.85)


def kitchen():
    # A familiar place, seen in muted afternoon light.
    rect(0, 0, W, H, lg(120, 112, 1142, 365, "182838", "617673", "819590", "324b56"))
    for j in range(17):
        for i in range(7):
            outline(j * 96, 6 + i * 96, 94, 94, "b3b691", 2, 0.24)
    # Window, condensation, back yard under rain.
    rect(551, -36, 512, 431, "182f3e")
    rect(569, -26, 476, 401, lg(0, 0, 0, 382, "a4c9c9", "d3c6aa", "799da0", "3a717e"))
    with clip((569, 0, 476, 376)):
        for x in [567, 682, 903, 973, 1042]:
            rect(x, 152, 11, 277, "619491")
            for i in range(8):
                oval(x + 12 * cos(i * 2), 86 + i * 8, 73 + i * 3, 58 + i, "527577", 0.18, 6)
        fill("M796 260L989 89L1085 182V402H803Z", "52787d")
        fill("M804 257L965 128L1082 210V418H805Z", "749393")
        rect(892, 223, 99, 135, "446e77")
        rect(895, 227, 93, 128, "dfb775", 0.6)
        rect(939, 224, 6, 129, "436675")
        rect(893, 266, 92, 5, "436675")
        rect(540, 297, 612, 100, lg(0, 300, 0, 378, "93aca1", "618e8d"))
        line(570, 301, 1041, 301, "e9e8c7", 2, 0.71)
        glow(807, 124, 370, "ffdf9d", 0.58)
    for x in (559, 788, 1028):
        rect(x, 0, 18, 364, "223c45")
        rect(x - 3, 0, 4, 355, "e3cca4")
    rect(550, 156, 501, 14, "273f49")
    rect(557, 154, 477, 5, "ffeec7")
    rect(546, 360, 520, 28, "304652", r=4)
    rect(546, 356, 521, 6, "e4d8a4")
    # Cotton curtain, fallen succulent leaves against the glass.
    for x, sign in [(554, 1), (1053, -1)]:
        with group(x, 0, sign, sy=1):
            fill(
                "M-19-10H98Q92 113 24 194L59 344Q20 366-28 342Z",
                lg(-26, 11, 78, 10, "433136", "b76541", "e39a5a", "f6cc86"),
            )
            stroke("M20-12Q14 129 5 193L23 336M62-13Q44 118 13 195L45 341", "773e37", 7, 0.57)
            stroke("M-27 210L25 199M-28 197L26 189", "51373c", 6)
    for b in range(7):
        with group(712, 290, 1, angle=b * 24 - 76):
            stroke("M0 19Q-1-22 19-82", "35564f", 5)
            fill("M6-19Q-32-61 23-104Q39-66 6-19Z", lg(0, -21, 3, -95, "35534c", "57745b"))
            stroke("M3-21L18-85", "9c9d65", 2)
    fill("M657 281H751L737 353H672Z", lg(663, 298, 734, 347, "af5a39", "713934", "492a32"))
    rect(652, 277, 108, 15, "b8663e", r=3)
    # Shelves.
    for x, y in [(25, -64), (228, -64), (395, -64), (1077, -37)]:
        rect(x, y, 156, 244, "385964", r=7)
        outline(x + 14, y + 12, 128, 218, "243d4a", 5, r=3)
        line(x + 8, y, x + 7, y + 244, "78918c", 3)
        rect(x + 117, y + 187, 12, 38, "e6b06b", r=4)
    rect(0, 389, 1348, 88, "254355")
    rect(-4, 366, 1280, 26, lg(0, 368, 0, 391, "8f9782", "44606a", "223c49"), r=2)
    line(0, 369, 1277, 369, "f0c786", 3, 0.75)
    for x in (311, 627, 912):
        rect(x, 401, 271, 77, "48646a", r=4)
        rect(x + 78, 415, 103, 9, "2c444c", r=4)
        rect(x + 80, 415, 99, 3, "ffcf85", r=2)
    # Dinner for three.
    for x, y in [(477, 365), (465, 345), (498, 323)]:
        fill(poly([(x - 88, y - 24), (x + 77, y - 24), (x + 48, y - 1), (x - 63, y - 1)]), "8fa39b")
        line(x - 88, y - 24, x + 77, y - 24, "ffda8d", 3)
        line(x - 78, y - 16, x + 67, y - 16, "416475", 3)
    stroke("M837 364V279C837 216 910 215 910 278", "223b43", 18)
    stroke("M832 353V277Q844 225 881 243", "e8d6a0", 3)
    rect(802, 344, 67, 17, "304b50", r=2)
    # Scuffed enamel refrigerator.
    rect(1120, 21, 440, 470, "344f5b", r=24)
    rect(1114, 18, 334, 470, lg(1135, 21, 1316, 471, "d9c28e", "c3b491", "87a3a0", "709495"), r=22)
    line(1114, 49, 1114, 437, "ffde9d", 5)
    rect(1112, 127, 330, 12, "4a605f")
    rect(1131, 176, 19, 122, "344955", r=11)
    rect(1134, 177, 9, 125, "598080", r=5)
    rect(1132, 182, 5, 98, "ffe3b2", r=3)
    rect(1131, 49, 19, 63, "536669", r=6)
    rect(1131, 49, 7, 58, "ffe3b2", r=3)
    with group(1190, 175, 1, -6):
        drawing()
    for x, y, v in [(1277, 76, -7), (1394, 41, 6), (1324, 390, -4)]:
        with group(x, y, angle=v):
            rect(-26, -15, 54, 46, "e5c680")
            rect(-26, -15, 54, 8, "957250")
            for j in range(3):
                line(-20, j * 7 + 2, 20, j * 7 + 2, "605641", 1.3, 0.55)
            oval(1, -13, 7, 7, "a13e36")
    rect(1460, 0, 140, 520, lg(1461, 0, 1533, 0, "162a39", "0c1e2b", "152c37"))
    # Pencil marks on the jamb.
    rect(0, 0, 278, 640, lg(0, 0, 310, 0, "102030", "193445", "63463c", "392d32"))
    line(273, 0, 273, 641, "ffc87b", 4, 0.75)
    for j, (y, z) in enumerate(
        [(194, "Sami  6"), (254, "Sami  5"), (317, "Sami  4"), (385, "Noor  2")]
    ):
        with group(132 + 8 * j, y, 1, -3 - 2 * j):
            line(-8, 6, 111, 12, "dba974", 2.4)
            text(z, 18, 0, 21, "ffc783", "Bradley Hand", 500)
    # Bent wooden chair in front, the corner of the table and a handle.
    with group(386, 201, 1, -7):
        for x in [5, 162]:
            rect(x - 7, 17, 15, 371, lg(x - 7, 0, x + 6, 0, "423138", "855336", "3b2c33"), r=7)
            for i in [0, 23]:
                oval(x, 13 + i, 14, 13, "563637")
        for x in range(31, 155, 31):
            rect(x, 55, 8, 188, "663e35")
        fill("M2 29Q79-18 166 27V65Q91 40 3 65Z", lg(0, 21, 0, 64, "d68d4d", "814332", "4a3033"))
        stroke("M1 29Q80-15 166 27", "ffce77", 3)
        rect(-7, 171, 182, 19, "663935", r=8)
        rect(-17, 212, 195, 29, "43262e", r=5)
    fill("M512 385L982 339L1112 379L1098 420L522 427Z", "3e3031")
    fill("M493 375L954 343L1119 376L544 407Z", lg(718, 364, 733, 403, "ae7043", "815437", "613535"))
    fill("M545 407L1119 376L1119 411L546 434Z", "472a2f")
    line(540, 408, 1116, 376, "de9654", 3)
    line(587, 412, 587, 502, "382637", 27)
    line(1054, 399, 1054, 488, "322531", 28)
    with group(940, 369, 1, -5):
        ring(29, -27, 19, 15, "ab5938", 7)
        rect(-27, -55, 56, 55, lg(-26, 0, 25, 0, "f9bd64", "ad543c", "6e4240"), r=7)
        oval(1, -54, 27, 5, "ffd98e")
        oval(1, -54, 23, 3, "572c32")
    fill("M651 0L900 0L464 649L-95 648Z", lg(637, 24, 300, 485, "fff0b737", "f9ce8e00"))
    glow(730, 165, 431, "ffdf9f", 0.26)
    rect(0, 0, 1600, 500, lg(0, 0, 0, 450, "041d301f", "263d4200", "3e7a7c44"))


def boat():
    # The same orange-red as Sami's shoes.
    shape(
        "M-127-55L-61-45L-24-107L9-44L123-65L81-2Q22 9-70 4Z",
        lg(-88, -30, 56, -27, "eec084", "ffde9f", "eb9a6b"),
        "714741",
        1.7,
    )
    fill("M-80-38L-24-107L20-23Z", "ffd692")
    fill("M-55-33L-24-107L-24-34Z", "ef9f61")
    fill("M-24-107L24-33L-24-34Z", "fff1c0")
    fill("M-126-55L-1-21L121-64L81-2L-75 4Z", lg(-95, -49, 24, 18, "f37842", "cb4734", "7a3535"))
    fill("M-1-21L122-63L81-2L-66 3Z", "ff8652", 0.81)
    stroke("M-125-55L-1-22L122-64M-26-104L18-30", "fff8c2", 2.1)
    north(58, -20, 9, "ffe1a2")


def water(t):
    im = still(kitchen)
    # Ripples refract a vertically inverted view of the room.
    with clip((0, 450, 1600, 350)):
        with group(-26, 0, 1.034, sy=1):
            for y in range(450, 806, 4):
                k = (y - 450) / 350
                sx = sin(y * 0.143 + t * 3) * 8 + sin(y * 0.52 - t * 2) * 5 + sin(y * 1.84 + t * 6) * 3
                src = (
                    448
                    - (y - 450) * 0.97
                    + (5 + 4 * k) * sin(y * 0.045 + t * 1.46)
                    + 4 * sin(y * 0.17 - t * 3.7)
                )
                with clip((0, y, 1600, 4.4)), group(sx, y + src, 1, sy=-1):
                    bitmap(im, a=0.84)
        rect(0, 450, W, 356, lg(0, 450, 0, 803, "29667760", "1d547688", "0b2437d6"))
    line(0, 450, 1600, 450, "ffdeab", 2, 0.49)
    r = Random(724)
    for i in range(153):
        y = r.uniform(452, 810)
        x = r.uniform(-155, 1630)
        v = r.uniform(0, 2 * pi)
        dy = sin(t * 1.26 + v) * 3
        k = (1 + sin(t * 1.6 + v)) / 2
        px = x + 18 * sin(t * 0.4 + v)
        length = r.uniform(8, 173)
        stroke(
            poly([(px, y + dy), (px + length * 0.35, y - 2), (px + length, y + 2 * k)], False),
            "9dd0d8",
            1.8,
            0.25 * k,
        )
    for i in range(13):
        x = 770 + sin(i * 253) * 146
        y = 540 + i * 21
        star(x + 7 * sin(2 * t + i), y, 7 + sin(i) * 2, "ffcb7f", bell(sin(t * 2.4 + i), 1, 0.45) * 0.9)
    glow(809, 519, 322, "ffdb8f", 0.25, 190)
    ripples(t * 0.64, 38, 498, 786, 99)
    # A tiny boat, moving on the current, briefly catches the sun.
    x = 502 + (t - 19) * 56 + 7 * sin(t * 2.4)
    y = 629 + 7 * sin(1.95 * t + 1.9) + 6 * cos(t * 2.6)
    a = 3.4 * cos(t * 2.4) + 2.2 * sin(t * 1.4 + 0.7)
    for j in range(3):
        p = (t * 0.72 + j / 3) % 1
        ring(x - 87 * p, y, 95 + 140 * p, 13 + p * 21, "e2ece0", 1.3, 0.32 * (1 - p))
    oval(x - 17, y + 5, 96, 11, "092436", 0.65, 5)
    for j in range(21):
        w = sin(t * 3.46 + j * 0.54) * 16
        line(
            x + w - 55 + j * 0.7,
            y + j * 3.3 + 4,
            x + w + 67 - j * 1.8,
            y + j * 3.3 + 4,
            "e58c55",
            3.6,
            0.28 * (1 - j / 22),
        )
    with group(x, y, 0.77, a):
        boat()
    glow(x + 27, y - 68, 83, "ffce72", 0.19)


def flood(t):
    setpiece(kitchen)
    with clip((604, 0, 395, 357)):
        rain(t, 406, 0.76, 0.5, 201)
        window_water(t, 325, 110, 0.83)
    water(t)
    glow(760 + 27 * sin(t * 0.62), 89, 627, "ffdd91", 0.33 + 0.055 * sin(t * 0.6))
    for i in range(47):
        x = 360 + (i * 673 + t * 13) % 793
        y = 499 - (i * 263 + t * 8) % 591
        oval(x, y + 4 * sin(t + i), 1.4, 1.4, "ffe6af", 0.36 + 0.15 * sin(t * 0.36 + i))
    rect(0, 0, 1600, 800, "10213c", 0.09)


def close(t):
    with camera(929 + 26 * (t - 26), 609, 2.34 + 0.04 * (t - 26), -0.42):
        flood(t)


def picture(t):
    with camera(1219, 245, 1.92):
        flood(t)
