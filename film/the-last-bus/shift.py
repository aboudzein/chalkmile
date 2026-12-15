"""On Call. Night exterior, the engineers’ desk and the reverse across the floor."""

from math import cos, sin
from random import Random

from dialogue import film_clock
from ink import (
    bell,
    camera,
    clip,
    fill,
    finish,
    glow,
    group,
    layer,
    lg,
    line,
    north,
    oval,
    ramp,
    rect,
    setpiece,
    shape,
    smooth,
    stroke,
    text,
)
from lead import evan
from rain import monitor, office, rain, skyline
from team import colleague
from timing import ON_CALL, screen_time

GOLD = "ffd58d"
ICE = "a5f6df"
BLACK = "071222"


def tower():
    with group(181, 88, 0.96):
        facade()


def facade():
    rng = Random(442)
    # The central bay has a warm light. Its two storeys share a structural grid.
    rect(-79, 0, 1412, 984, "091222")
    rect(-41, -14, 1412, 23, lg(14, -14, 15, 6, "85909a", "163041", "050f1f"))
    rect(74, -79, 188, 68, "0e1d2b")
    for j in range(6):
        line(81, -72 + j * 10, 257, -72 + j * 10, "263948", 3)
    rect(282, -42, 120, 37, "0e2232")
    for x in [924, 955, 1055]:
        line(x, 0, x, -145, "142533", 3)
    path = "M0 0L-173 101L-173 1090L0 1032Z"
    fill(path, lg(-96, 132, -39, 126, "071525", "0a192b", "101e31"))
    stroke("M0 1L-173 101L-173 1090", "2a4654", 5)
    for j in range(3):
        with group(-173, j * 346 + 161):
            for i in range(5):
                with group(i * 33, 73 - i * 19):
                    fill(
                        "M0 0L25-15L25 217L0 232Z",
                        lg(0, 0, 22, 210, "508a9a", "1a3548", "050f1d"),
                        0.18 + 0.53 * rng.random(),
                    )
                    for n in range(24):
                        line(0, n * 9, 24, n * 9 - 13, "06101e", 3, 0.64)
    rect(-16, -8, 17, 1140, "111f2b")
    line(-15, -3, -15, 1100, "7297a4", 3)
    rect(2, 8, 1333, 107, lg(36, 8, 36, 118, "112637", "1b3140", "0e1e2e"))
    north(89, 62, 34, GOLD)
    north(116, 39, 12, GOLD)
    glow(89, 62, 99, "ffad50", 0.29)
    text("NORTHSTAR", 151, 79, 53, "ffdb96", "sans", 690, tracking=8)
    text("NORTHSTAR", 151, 79, 53, "ffc567", "sans", 690, tracking=8, a=0.42, blur=13)
    for x in range(1, 1261, 207):
        line(x, 8, x, 114, "010918", 2, 0.7)
    for row in range(3):
        y = 124 + row * 321
        with group(0, y):
            rect(2, 0, 1333, 270, lg(0, 0, 0, 270, "07101c", "0d2a40", "050c19"))
            for i in range(7):
                x = 16 + i * 181
                with group(x):
                    warm = row == 0 and 1 <= i <= 4
                    palette = (
                        ("ffc17d", "eda565", "6e4241", "163448")
                        if warm
                        else ("29475e", "31596b", "16273c", "081626")
                    )
                    rect(
                        0,
                        0,
                        174,
                        264,
                        lg(0, 0, 0, 258, *palette),
                        1.0 if warm else 0.4 + 0.48 * rng.random(),
                    )
                    fill("M0 2H175V39L101 97H0Z", "071626", 0.28)
                    if warm:
                        rect(58, 50, 115, 110, "243749", 0.55)
                        rect(104, 67, 55, 91, "b37853", 0.53)
                        for j in range(8):
                            rect(74, 71 + j * 10, 65, 2, "f2c982", 0.42)
                        rect(0, 0, 174, 12, "172437")
                        rect(9, 33, 152, 5, "ffeab1")
                        glow(98, 38, 144, "ffa859", 0.75, 53)
                        glow(123, 72, 105, "ffb256", 0.39)
                    else:
                        for n in range(15):
                            rect(0, n * 13, 173, 6, "06101f", 0.7)
                        if rng.random() < 0.42:
                            rect(11, 44, 113, 5, "6d9ead", 0.46)
            rect(1, 264, 1328, 54, lg(0, 264, 0, 316, "081726", "243d4a", "122535", "0d192a"))
            for k in range(12):
                x = rng.randint(6, 1171)
                w = rng.randrange(47, 123)
                line(x, 274, x + w, 274, "66abba", 2, 0.6)
            rect(1, 321, 1328, 6, "071423")
            if row == 0:
                continue
            rect(0, 178, 1328, 86, "061423", 0.89)
            for k in range(12):
                x = 61 + k * 101
                rect(x, 150, 83, 49, "0a1a2c")
                if rng.random() < 0.43:
                    glow(x + 41, 169, 88, "68d7cc", 0.54)
                    rect(x + 4, 154, 75, 37, "93e2de", 0.69)


def rooftop(t):
    with group():
        # Roof furniture rises out of the frame, silhouetted against a low sky.
        rect(84, -107, 190, 124, "0a1421")
        line(614, 0, 614, -175, "0b1c2c", 8)
        line(649, 0, 649, -230, "091724", 5)
        for y in range(0, 189, 39):
            line(620, -y, 694, -y - 17, "0a1522", 4)
        light = 0.36 + 0.54 * bell((t + 0.66) % 1.67, 0.84, 0.14)
        oval(649, -230, 5, 6, "ff5756", light)
        glow(649, -230, 43, "ff5044", light)
        setpiece(tower, offset=-188 - 181 * 1.16 / 0.96, oy=-96 - 88 * 1.16 / 0.96, scale=1.16 / 0.96)
    with group(-188, -96, 1.16):
        # Occupied desk, moving colleague. Figures seen through the glass are
        # deliberately anonymous until the cut to the notebook.
        with clip((0, 125, 1322, 259)):
            for i, x in enumerate([63, 234, 415, 741, 889]):
                oval(x, 292, 34, 59, "0d1c2c")
                with group(x - 6, 239, 1.0, 6 * sin(1.7 * t + i)):
                    oval(0, 0, 23, 27, "09182a")
                    oval(6, 2, 19, 21, "18202a")
                    oval(18, 1, 8, 13, "3a2a32")
            u = smooth(t, -0.62, 2.18)
            with group(699 - 166 * u, 318 + 4 * (1 - u) * sin(11 * t), 1, -6 * u):
                fill("M-23-130Q-44-115-48-35L-48 48H56L37-93L11-128Z", "071625")
                oval(-6, -148, 24, 29, "101622")
                oval(-13, -159, 23, 14, "121a27")
                stroke("M-31-154L-35-141L-29-126", "905040", 4)
                stroke("M-34-97L-48-39L-91-32", "101c28", 20)
            for i in range(7):
                with group(131 + 166 * i, 253 + 8 * cos(i)):
                    rect(-41, 0, 85, 62, "091523", r=5)
                    rect(-3, 58, 10, 14, "091422")
                    line(-41, 1, 37, 1, "aae9e2", 2, 0.54)
                    glow(-50, 25, 77, "6fccc2", 0.41)
            rect(0, 319, 1359, 73, "071121")
            for x in [216, 582, 802]:
                line(x, 121, x, 175, "152231", 4)
                oval(x, 176, 23, 10, "142431")
                oval(x, 184, 17, 5, "ffdf99")
                glow(x, 193, 100, "ffb453", 0.73)
            fill(
                "M0 126H1340V393H0Z",
                lg(0, 233, 929, 386, "0a294599", "aad1cb11", "44607742", "1c405699"),
            )
            fill("M16 123H295L109 383H-21ZM558 123H619L423 383H362Z", "ace3ef", 0.09)
            for x in range(2, 1320, 90):
                w = 7 if x % 180 == 2 else 3
                rect(x, 118, w, 290, "091722")
                line(x + w, 118, x + w, 388, "ffcc86", 1, 0.62)
            rect(4, 198, 1278, 5, "102336")
        rect(-13, 390, 1335, 6, "3b5460")


def exterior(t):
    u = ramp(t, 0, 2.68)
    with camera(882 + 26 * u, 324, 1.20 + 0.07 * u):
        setpiece(skyline)
    with group(792 - 75 * u, 185 - 42 * u, 0.9 + 0.19 * u, -4.3 + 1.5 * u):
        rooftop(t)
    rain(t, 674, 1.06, 0.48)
    rain(t, 190, 2.14, 0.33, 434)
    rect(0, 0, 1600, 800, lg(9, 161, 753, 267, "061221ff", "071627d8", "0818296e", "00102000"))
    rect(0, 0, 1600, 800, lg(0, 505, 0, 814, "07142200", "061221e2"))
    a = smooth(t, 0.025, 0.34) * (1 - smooth(t, 2.36, 2.68))
    with group(125 + 10 * u, 409):
        north(19, -158, 21, "ffd98a")
        text("THIRTEEN SECONDS EARLIER", 64, -147, 27, "ffda9e", "sans", 640, tracking=4, a=a)
        text("On Call", -4, 16, 155, "ffefcc", "display", 545, tracking=-6, a=a)
        line(4, 66, 117 + 184 * smooth(t, 0, 1.11), 66, "ebbf81", 3, a * 0.86)
    # A foreground flue crosses the lens on the downbeat.
    x = 2010 - 2370 * smooth(t, 2.22, 2.84)
    if x < 1860:
        rect(x, -11, 672, 849, "030d1c", 0.99, blur=46)
        line(x, -31, x, 841, "7eb1bf", 12, 0.4, 24)
    rect(0, 0, 1600, 800, "061121", 1 - smooth(t, -0.14, 0.23))


def seat():
    shape(
        "M12 925L13 433Q15 318 141 293L340 268Q429 270 468 425L477 884Z",
        lg(35, 352, 427, 694, "294558", "0e1d31", "070f21"),
        "050d19",
        7,
    )
    stroke("M26 655L33 422Q42 345 121 323L404 288", "708a8d", 4, 0.77)
    for y in range(364, 730, 8):
        line(98, y, 403, y - 23, "4b6374", 2, 0.33)


def shoulders(t, evan_side):
    # Defocused reverses retain the same screen direction across the conversation.
    with layer(blur=9):
        if evan_side:
            with group(70 - 17 * sin(t * 1.27), 7 + 9 * sin(2.08 * t), 1.17):
                fill(
                    "M-496-92H53Q138-101 158-29Q239-27 221 48Q265 81 209 123Q225 161 188 207Q216 308 156 344L156 379Q284 397 297 507Q445 563 462 840H-455Z",
                    lg(-32, 73, 349, 525, "070e1b", "111729", "192337", "0a1526"),
                )
                fill("M182 45Q192 95 122 136Q164 66 101 64L169 18Z", "475265", 0.69)
                stroke(
                    "M11 338Q120 305 170 392Q264 422 281 501L251 524Q401 540 421 721",
                    "5897a0",
                    14,
                    0.63,
                )
                stroke("M-76 406Q46 377 132 431L235 502Q194 422 43 379", "2a4b5a", 27, 0.91)
                stroke("M199 185Q227 188 226 231Q220 262 197 270M204 195L124 182", "0a1023", 13)
                stroke("M114 178L207 191Q224 189 222 213", "b5bbbd", 5, 0.71)
                stroke("M42 39Q89 130 8 150M50 3Q142-7 137 86", "657482", 8, 0.64)
        else:
            with group(1543 + 12 * sin(1.32 * t), 11 + 5 * cos(t)):
                fill(
                    "M-61-71L45-97H437V919H-374L-333 523Q-288 385-122 331L-92 238L-136 126Z",
                    lg(-328, 323, -25, 494, "566656", "1b3942", "0a1425"),
                )
                stroke("M-97 308L-214 411L-149 403L-285 599", "6e826e", 12, 0.75)


def hero(t, x, y, size, distance=0, cover=False, edge=True):
    # Keep the moving background beyond the gate, even as the lens widens.
    bg = max(1.355, 0.96 + size * 0.32)
    with layer(blur=1.36 + 1.54 * size), camera(663 + distance, 386, bg):
        office(t, 0.41 + smooth(t, 12, 24) * 0.46)
    with group(x - 248 * size, y - 191 * size, size):
        seat()
    with group(x, y, size):
        evan(t)
    glow(x + 36 * size, y + 166 * size, 387, "f5964e", 0.13)
    glow(x + 523 * size, y + 309 * size, 480, "72c8cb", 0.16 + 0.09 * bell(t, 22.79, 0.24))
    if edge:
        with group(1623 - 64 * size + distance * 0.49, 59 + 9 * sin(t), -1.16, sy=1.17):
            monitor()
    if cover:
        shoulders(t, False)
    rect(0, 0, 1600, 800, lg(34, 54, 1600, 106, "060f2088", "120e2100", "000d2200", "06122569"))


def what_broke(t):
    # Follow the pencil up to Evan. He looks up a beat before he turns to Mark.
    u = ramp(t, 3.65, 5.78)
    v = smooth(t, 3.61, 4.56)
    # Let the falloff of the desk lamp pass over his face during the tilt.
    scale = 0.852 + 0.075 * u + 0.62 * (1 - v)
    x = 369 - 31 * u + 96 * (1 - v)
    y = 105 - 641 * (1 - v)
    hero(t, x, y, scale, -49 + 58 * u, True, False)
    shadow = smooth(t, 3.83, 4.35)
    h = 462 * shadow
    rect(
        0,
        0,
        1600,
        800,
        lg(495, -245 + h, 529, 138 + h, "020b1d00", "0f1d3600", "060f29ab"),
        0.79 * (1 - shadow),
    )
    glow(911, 781, 447, "76cfd1", 0.24)


def reverse(t):
    serious = t > 25
    u = ramp(t, 32.84, 36.2) if serious else ramp(t, 5.72, 9.44)
    with layer(blur=2.9 + u), camera(910 - 36 * u, 380, 1.41 + 0.09 * u):
        office(t, 0.23)
    with group(
        1254 + 49 * u,
        44 - 62 * u if serious else 104,
        -(1.21 + 0.23 * u if serious else 0.98 + 0.067 * u),
        sy=1.21 + 0.23 * u if serious else 0.98 + 0.067 * u,
    ):
        colleague(True, t)
    glow(1383, 286, 328, "ffaf55", 0.21)
    glow(553, 594, 422, "8edbd6", 0.22)
    if not serious:
        shoulders(t, True)
    else:
        with group(-21 - 51 * u):
            monitor()


def grin(t):
    u = ramp(t, 9.47, 11.92)
    hero(t, 493 - 15 * u, 98 - 18 * u, 1.05 + 0.085 * u, -22 + 19 * u)


def greeting(t):
    u = ramp(t, 13.14, 14.32)
    hero(t, 443 - u * 9, 91 + 17 * u, 0.95, -19 + 15 * u)


def listening(t):
    u = ramp(t, 15.11, 19.12)
    v = smooth(t, 16.07, 17.96)
    hero(t, 491 - 54 * u - 40 * v, 78 - 36 * u - 22 * v, 1.28 + 0.10 * u + 0.16 * v, 14 + 29 * u)


def order(t):
    u = ramp(t, 20.71, 22.57)
    hero(t, 419 + 27 * u, 81 - 26 * u, 0.947 + 0.12 * u, -42 + 16 * u)


def clue(t):
    # Hold on his pupils darting from one time to the other.
    u = ramp(t, 25.13, 27.62)
    hero(t, -28 - 88 * u, -249 - 29 * u, 2.71 + 0.21 * u, -55 + 113 * u, False, False)
    glow(1456, 594, 559, "79ebe1", 0.19)


def question(t):
    u = ramp(t, 27.21, 30.77)
    hero(t, 432 + 22 * u, 53 + 47 * u, 1.08 - 0.08 * u, -15 + 12 * u, True, False)


def promise(t):
    u = ramp(t, 39.48, 41.85)
    hero(t, 511 - 79 * u, 83 - 31 * u, 1.09 + 0.25 * u, 24 * u)


def poster():
    t = 9.64
    with film_clock(screen_time(ON_CALL + t)):
        hero(t, 877, 137, 0.943, 15, False, False)
    rect(0, 0, 1600, 800, lg(30, 35, 1122, 25, "041122ff", "071424bf", "0715273d", "03112300"))
    finish(t, 0.104)


def gallery():
    rng = Random(60)
    with group(0, -94):
        setpiece(skyline)
    rect(0, 0, 1600, 800, lg(0, 0, 30, 720, "0c223e3f", "23526c3c", "0c223a72", "071425eb"))
    for i in range(16):
        x = 107 * i - 4
        rect(x, 0, 8 if i % 3 else 24, 601, "0b1a2a")
        rect(x + 8, 0, 2, 601, "637986")
        rect(x + 9, 116, 96, 271, "ffbf96", 0.024 + (0.05 if i % 2 else 0))
    for y in range(91, 166, 13):
        rect(2, y, 1600, 7, "102a40", 0.6)
    rect(0, 228, 1600, 13, "0a1c2a")
    rect(0, 81, 1600, 19, "091727")
    rect(0, 0, 1600, 91, lg(0, 0, 0, 81, "030a18", "183244", "0c1729"))
    for x in [-101, 168, 417, 680, 910, 1188, 1410, 1682]:
        line(x, 0, 800 + (x - 800) * 0.57, 82, "050e1e", 5)
    for col in range(5):
        x = 111 + col * 341
        for row in range(3):
            i = 1 - 0.21 * row
            y = 22 + row * 26
            a = (x - 800) * i + 800
            line(a - 85 * i, y, a + 85 * i, y, "4a6370", 12)
            line(a - 81 * i, y - 2, a + 81 * i, y - 2, "c9eddf", 6)
            glow(a, y, 158 * i, "8cdaba", 0.27, 54)
    rect(622, 80, 357, 255, lg(751, 91, 751, 376, "0e1b2b", "152b3c", "204358"))
    rect(622, 78, 356, 7, "071426")
    north(800, 174, 47, "ffda93")
    north(836, 142, 15, "ffe6aa")
    text("NORTHSTAR", 800, 263, 32, "ffe3a6", "sans", 650, "center", 6)
    glow(791, 190, 237, "f0bb6f", 0.4)
    for i in range(4):
        x = [188, 474, 1163, 1456][i]
        y = [190, 147, 161, 202][i]
        line(x, 8, x, y, "051323", 4)
        rect(x - 34, y - 17, 68, 27, "10273c", r=5)
        oval(x, y - 16, 19, 8, "081626")
        oval(x, y + 11, 27, 6, "ffde9e")
        glow(x, y + 8, 141, "fdac58", 0.72, 120)
        glow(x, y + 23, 59, "ffe3a8", 0.5)
    for i in range(80):
        x, y = rng.randrange(1601), rng.randrange(247, 456)
        c = rng.choice(("ffe2a6", "fdb568", "aef3eb"))
        oval(x, y, 3, 3, c, 0.79)
        glow(x, y, 23, c, 0.49)
    rect(0, 351, 1600, 534, lg(0, 352, 0, 800, "102d3d", "274053", "07182c"))
    for i in range(12):
        x = 115 * i
        line(x, 354, 800 + (x - 800) * 6.5, 800, "0c1d2e", 4)
    for i in range(7):
        y = 350 + 9 * i * i
        line(0, y, 1600, y, "0d1e2e", 3)


def cubicle(i):
    rng = Random(i + 1232)
    # Two monitors per station. Same Northstar window in each, mixed case files.
    for j in range(2):
        with group(115 * j - 65, 0):
            y = 8 if j else 3
            rect(-6, 38, 10, 49, "081523")
            rect(-33, 78, 66, 6, "071521", r=3)
            rect(-61, -32 + y, 120, 85, "050c17", r=5)
            rect(-57, -29 + y, 111, 75, lg(0, -33, 45, 51, "296671", "4f9caa", "305462"), r=2)
            rect(-57, -29 + y, 111, 13, "11394d")
            north(-47, -23 + y, 5, "ffce88")
            rect(-39, -25 + y, 25, 3, "f6d39c", 0.77)
            if j:
                for n in range(10):
                    rect(-51, -11 + 6 * n + y, rng.randrange(17, 92), 3, "c7f6e6", 0.69)
            else:
                rect(-51, -10 + y, 34, 45, "5dc3c9", 0.82, r=2)
                rect(-12, -10 + y, 62, 18, "153a49", 0.64, r=2)
                for n in range(5):
                    rect(-12, 12 + 6 * n + y, rng.randrange(19, 57), 3, "aff2e1", 0.67)
                line(-49, 23 + y, -22, 8 + y, "b0e5c1", 3)
                oval(-31, 13 + y, 5, 5, "ffcf88")
            line(-59, -29 + y, 50, -29 + y, "7ad3cd", 1.9, 0.66)
            glow(0, 27, 116, "69eee3", 0.49, 94)
            oval(46, 49 + y, 2, 1.3, "86ffba")
    rect(-160, 84, 320, 8, "494957")
    rect(-160, 92, 320, 72, lg(0, 91, 0, 169, "0a1b2c", "0a1425"))
    rect(-159, 84, 318, 3, "8ea9a8", 0.77)
    rect(99, 49, 23, 32, "a89075" if i % 2 else "608594", r=4)
    oval(110, 49, 12, 3, "d8b36b")
    oval(110, 49, 9, 2, "1d1821")
    if i % 3 == 0:
        rect(-151, -103, 7, 185, "102332")
        line(-147, -101, -96, -136, "172735", 7)
        oval(-112, -122, 20, 16, "1b2e38")
        oval(-108, -111, 19, 6, "ffdfa2")
        glow(-106, -107, 113, "ffae5d", 0.66)
        glow(-103, 5, 97, "ffaf58", 0.24, 144)
    rect(137, 17, 4, 76, "1a2e42")
    rect(125, 13, 27, 17, "305870", r=3)
    text(f"{i:02}", 138, 26, 12, "d8ede4", "mono", 600, "center")


def worker(i, t):
    angle = 6 * sin(t * 1.84 + i * 5.6) + 3 * sin(t * 3.19 + i)
    shift = 4 * cos(t * 1.57 + i * 0.7)
    c = ["101628", "172a39", "3a2b34", "22374a", "0c172a"][i % 5]
    with group(-33 + 12.4 * (i % 5), 80, 1, angle * 0.54):
        fill(
            "M-77 96L-67 6Q-56-29-14-29L-14-61L15-60L17-27Q51-20 61 0L82 91Z",
            lg(-55, -61, 70, 91, "43868d", c, "06121e"),
        )
        stroke("M-69 38Q-75-14-34-27M62 13L51-6L18-23", "7bc2bc", 3, 0.74)
        with group(shift, -59, 1, angle):
            oval(0, -12, 40, 49, "925248")
            if i % 3 == 1:
                oval(-29, -51, 23, 21, "151523")
            oval(-2, -19, 39, 44, lg(-42, -49, 35, 22, "376779", "1c2433", "161521", "0a1729"))
            if i % 4 == 2:
                for j in range(7):
                    oval(33 * cos(j * 0.69), 33 * sin(-j * 0.69) - 24, 18, 19, "101826")
            if i % 3 == 0:
                oval(-21, 9, 33, 43, "12182a")
            # Headset and over-ear pad.
            stroke("M-40 0Q-49-68-2-68Q45-69 39 0", "050e1d", 8)
            stroke("M-41-24Q-41-71-2-71Q44-70 43-15", "5b9da4", 3)
            oval(-39, -4, 11, 20, "0c1b2b")
            oval(38, -3, 12, 20, "081628")
            line(43, -8, 43, 0, "89f3d3", 3, 0.84)
            stroke("M38 8Q54 27 55 35", "101826", 4)
            if i % 4 == 2:
                # One caseworker adjusts a headset, another leans to listen.
                reach = 0.45 + 0.55 * sin(1.89 * t + i)
                stroke(f"M65 122L75 {60 + reach * 13}L46 {14 + reach * 35}", "122e42", 25)
                oval(45, 12 + reach * 35, 10, 18, "945646")
    shape(
        "M-62 187L-76 83Q-77 52-49 47Q5 38 43 46Q61 49 61 73L53 184Z",
        lg(-76, 41, 60, 151, "283d50", "081829", "040c1d"),
        "071220",
        4,
    )
    stroke("M-75 84Q-74 50-48 49L38 46", "486073", 3, 0.75)


def floor(t):
    u = ramp(t, 30.55, 33.56)
    v = smooth(t, 30.33, 33.75)
    with camera(824 - 25 * u, 359 + 39 * u, 1.27 - 0.26 * v):
        setpiece(gallery)
    # A real spatial reveal: separate tracks for back desks, near rows and
    # the dark foreground give a widening aisle as the camera pulls away.
    for j, (y, n, s) in enumerate(((376, 6, 0.68), (457, 5, 0.88), (581, 4, 1.16), (732, 3, 1.51))):
        z = 1.43 + 0.07 * j - (0.43 + 0.07 * j) * v
        with group(804 + 57 * (1 - v) * (j - 1), 397 + (y - 397) * z, z):
            for k in range(-n, n + 1):
                if k == 0:
                    continue
                x = (k - 0.5 * (1 if k > 0 else -1)) * 306 * s + (50 + 37 * j) * (1 if k > 0 else -1)
                if abs(x) > 898 / z + 193 * s:
                    continue
                idx = 4 + j * 12 + k
                with group(x, 0, s):
                    cubicle(idx)
                    if (idx + j) % 11 != 0:
                        worker(idx, t)
            if j == 0:
                rect(-1180, -196, 2360, 451, lg(0, -141, 0, 186, "33698300", "2c668439", "22577510"))
    glow(1473, 303, 393, "ff9e51", 0.27)
    glow(223, 506, 352, "78c8cc", 0.19)
    rect(0, 0, 1600, 800, lg(0, 270, 0, 811, "030a1c00", "03111d0d", "05112499"))
