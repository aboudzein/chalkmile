"""The apartment, the piano lesson and the first webpage."""

from math import sin
from random import Random

from ink import (
    anim,
    bell,
    blink,
    camera,
    clip,
    fill,
    glow,
    group,
    layer,
    lg,
    line,
    oval,
    ramp,
    rect,
    ring,
    setpiece,
    shape,
    smooth,
    stroke,
    text,
)

from .cast import Acting, boy, dad
from .keepsakes import legs, resting_hand
from .light import dust, snow
from .script import lips


def wall():
    # The family live over a tram line. Keep the silhouettes legible when
    # the image goes out of focus with the camera at the piano.
    r = Random(436)
    rect(0, 0, 1600, 800, lg(80, 20, 1440, 770, "281e33", "693038", "a05538", "572633", "2e202f"))
    for i in range(29):
        x = i * 58
        line(x, 0, x, 800, "481c2a", 2, 0.47)
        line(x + 4, 0, x + 4, 800, "ffba71", 2, 0.09)
        for j in range(13):
            with group(x + 28, j * 70, 0.7):
                stroke("M0-19Q17-7 13 0Q0 5 0 16Q1 6-13 0Q-15-11 0-19Z", "bb814f", 2, 0.21)
    # Window, sashes and a row of rooftops in winter dusk.
    rect(424, -85, 659, 642, "1e1528", r=3)
    rect(450, -51, 619, 584, lg(638, 0, 677, 532, "1c2848", "3b566e", "ed9761", "493244"))
    with clip((450, 0, 619, 520)):
        for j in range(21):
            x = 452 + j * 36
            y = r.uniform(63, 212)
            rect(x, y, 58, 480, "283957", 0.58)
            for k in range(11):
                if r.random() > 0.41:
                    rect(x + 6, y + 12 + k * 26, 13, 16, r.choice(["fdca86", "f3a367", "ffe5a6"]), 0.75)
        for j in range(7):
            x = 420 + 109 * j
            y = r.uniform(187, 310)
            rect(x, y, 112, 410, lg(x, y, x, 559, "2f2a40", "191832"))
            rect(x - 3, y, 122, 13, "151c37")
            line(x, y, x + 114, y, "ffe3ae", 2)
            for n in range(3):
                for k in range(6):
                    c = r.choice(["feb956", "ffeca5", "25213a", "1e294d"])
                    rect(x + 14 + n * 31, y + 22 + 48 * k, 16, 27, c, 0.91)
                    if k < 3 and n == 1:
                        glow(x + 23 + n * 31, y + 20 + 48 * k, 39, "ffc985", 0.43)
            rect(x + 9, y - 20, 21, 25, "1e2843")
        for x, y in [(563, 165), (602, 213), (750, 124), (966, 130), (848, 161)]:
            line(x, 329, x, y, "171d35", 3)
            line(x - 19, y + 19, x + 23, y + 19, "171d35", 3)
            stroke(f"M{x} {y}q-17 29-31 50", "11152a", 1.6)
        stroke("M435 59Q760 295 1119 68M408 91Q708 309 1087 93", "0f1327", 3, 0.85)
        for j in range(67):
            x, y = r.uniform(452, 1087), r.uniform(91, 499)
            oval(x, y, r.uniform(3, 9), r.uniform(3, 9), "ffde9d", r.uniform(0.09, 0.33), 4)
        rect(448, 0, 637, 520, lg(514, -30, 978, 500, "40cfff29", "ffb78500", "13344ec0"))
        with group(723, 266, 1, 22):
            for k in [-120, 133, 166]:
                rect(k, -373, 28, 769, "fae7c7", 0.105)
    for x in [444, 757, 1054]:
        rect(x, -13, 28, 543, lg(x, -8, x + 31, 0, "e7985c", "592539", "321729"))
        line(x + 3, 0, x + 3, 520, "ffe198", 3, 0.78)
    rect(443, 205, 622, 22, "321e2c")
    rect(443, 207, 622, 5, "db754c")
    rect(412, 515, 701, 22, "5c2c27")
    line(419, 515, 1099, 515, "f7b967", 7)
    # Persian red curtains.
    for x, flip in [(364, 1), (1122, -1)]:
        with group(x, 0, flip, sy=1):
            path = "M22-30H224Q194 183 111 320L159 570L-12 606Z"
            shape(
                path, lg(-8, 30, 180, 63, "36192c", "8b2e31", "512132", "b14633", "782638"), "311629", 4
            )
            with clip(path):
                for j in range(6):
                    stroke(
                        f"M{42 + j * 37} -19 L{42 + 13 * j} 324L{19 + 34 * j} 625", "ff9061", 8, 0.23
                    )
                stroke("M37 306L134 331M43 309L149 344", "efaa5b", 7)
            stroke("M224-14Q194 181 111 320L153 565", "ef9752", 5, 0.86)
    rect(0, 553, 1600, 247, lg(600, 543, 618, 754, "451e2a", "230f24"))
    # Dog-eared music books, LPs and a small vintage receiver.
    with group(16, 0):
        rect(-60, 5, 399, 814, lg(0, 0, 237, 21, "26182c", "3d202c", "241324"))
        for row in range(4):
            y = 156 + row * 163
            x = -10
            while x < 291:
                w = r.uniform(9, 31)
                h = r.uniform(64, 142)
                c = r.choice(
                    ["a74239", "d09459", "283d4f", "465d67", "6e2a2a", "8c724c", "526051", "b26744"]
                )
                with group(x, y, 1, r.uniform(-4, 5)):
                    rect(0, -h, w, h, c, r=2)
                    line(3, -h, 3, -1, "ffdd96", 1, 0.64)
                    rect(2, -h + 12, w - 3, 4, "eab970", 0.66)
                    if r.random() > 0.6:
                        rect(3, -h + 20, w - 6, 22, "f8d594", 0.8)
                x += w + 3
            rect(-30, y, 360, 18, "1b1423")
            line(-20, y, 328, y, "d07442", 5)
        rect(313, 0, 17, 800, "663226")
        line(322, 0, 322, 800, "e1934c", 4)
        rect(20, 232, 223, 83, "593b36", r=10)
        rect(29, 240, 205, 65, "302636", r=7)
        rect(38, 244, 184, 20, "f6ad5d", r=4)
        for i in range(21):
            line(42 + i * 8, 247, 42 + i * 8, 252 + i % 3 * 3, "713332", 2)
        for x in [55, 204]:
            oval(x, 283, 16, 16, "110e21")
            ring(x, 283, 16, 16, "da976e", 3)
            line(x, 283, x + 3, 269, "fbcb81", 2.4)
    with group(1393, 160, 1, -4):
        rect(-152, -207, 297, 385, "241323", r=4)
        rect(-146, -202, 284, 377, "ca7e4c", r=3)
        rect(-139, -194, 270, 362, "ffdaa2")
        rect(-122, -167, 236, 316, "243444")
        oval(4, -64, 83, 87, "dd7341")
        for x, h in [(-56, 55), (-8, 105), (44, 86)]:
            rect(x - 13, h - 149, 26, 138, "ffe3a8")
            rect(x + 13, h - 130, 9, 83, "a4453b")
        text("JAZZ", 1, 123, 59, "ecb36b", "display", 710, "center", 5)
    with group(521, 442):
        for k in range(12):
            with group(0, 52, 1, k * 12 - 72):
                x = r.uniform(31, 98)
                line(0, 0, 4, -x, "3b3632", 3)
                shape(
                    f"M2 {-x / 2}Q-23 {-x} 0 {-x - 38}Q42 {-x} 2 {-x / 2}",
                    r.choice(["385143", "2f4545", "678058"]),
                    "403333",
                    2,
                )
        fill("M-57 19H57L41 78H-42Z", "b04c35")
        rect(-64, 11, 125, 17, "ef8850", r=4)
    glow(790, 179, 650, "fc8b42", 0.37)
    glow(1021, 96, 346, "7bceff", 0.28)
    rect(0, 0, 1600, 800, lg(190, 579, 670, 188, "0b1025a7", "27102000"))


def lamp(t):
    line(0, -104, 0, 222, "150f1c", 15)
    ring(0, 54, 13, 10, "e5a457", 4)
    oval(0, 229, 71, 22, "1d1522")
    rect(-44, 213, 88, 11, "deb067", r=4)
    shape(
        "M-91-108L87-108L154 69Q-6 104-154 69Z",
        lg(-115, 3, 138, 74, "8e3930", "ffad4b", "fff19d", "ffd16a", "a9482c"),
        "593028",
        4,
    )
    for i in range(-7, 8):
        line(i * 12, -105, i * 20, 75, "ba5c37", 3, 0.26)
    oval(0, 69, 152, 21, "ffeb9c")
    glow(34, 28, 341, "ff9f46", 0.56 + 0.01 * sin(4.2 * t))
    glow(5, 65, 243, "ffda65", 0.36, 81)


def interior(t, travel=0, zoom=1.13, blur=3):
    # Enlarge the set before translating so the outside of the wall never enters.
    with layer(blur=blur), camera(800 + travel, 371, zoom):
        setpiece(wall)
        with clip((503, 0, 538, 517)):
            snow(t, amount=0.42)
        with group(1201, 303, 0.89):
            lamp(t)
    glow(1168 - 1.9 * travel, 296, 529, "ff9945", 0.28)
    rect(0, 0, 1600, 800, lg(0, 640, 3, 277, "160e2388", "27061800"))


def wheel(x, y, r, roll=0):
    with group(x, y, r / 263, roll):
        oval(0, 0, 260, 260, "071927", 0.24)
        for j in range(15):
            with group(0, 0, 1, 12 * j):
                line(-1, -236, 1, 236, "b3b7b2", 3, 0.92)
                line(4, -236, 6, 236, "1d2936", 2)
        for r_, c, width in [
            (261, "061025", 30),
            (269, "776965", 6),
            (245, "1d2b36", 10),
            (236, "cac5a6", 6),
            (218, "191728", 12),
            (219, "85a6ac", 5),
            (35, "06131e", 21),
            (29, "97ada8", 8),
        ]:
            ring(0, 0, r_, r_, c, width)
        for z in range(3):
            with group(0, 0, 1, z * 120):
                rect(-22, -238, 44, 14, "ffbe56", r=4)
        oval(3, -5, 17, 17, "e6c990")


def chair_back():
    shape(
        "M-186 471L-157 892L-99 991L251 922L197 539Z",
        lg(-183, 498, 28, 893, "544045", "1c1d2a", "070f20"),
        "050e1b",
        12,
    )
    stroke("M-139 939L-204 432Q-213 401-235 404L-328 418", "081425", 39)
    stroke("M-139 939L-204 432Q-213 401-235 404L-328 418", "99aeae", 20)
    line(-256, 405, -333, 416, "0a1526", 38)
    line(-259, 401, -332, 412, "637b8a", 7)


def chair_front(roll=0):
    stroke("M-10 1003L443 1032L508 1281L679 1301", "0a1624", 45)
    stroke("M-10 1003L443 1032L508 1281L679 1301", "77909a", 26)
    rect(-95, 726, 477, 43, "121626", r=15)
    line(3, 724, 349, 724, "7b7775", 7)
    with group(68, 1004, 0.95, sy=1):
        wheel(0, 0, 267, roll)
    wheel(480, 1201, 71, roll * 3.8)


def piano_lid(t, x=0, y=0, scale=1):
    with group(x, y, scale):
        rect(-286, 31, 2392, 432, lg(0, 0, 0, 274, "a5542e", "55212a", "220f1b", "150f1c"))
        rect(-300, 0, 2426, 45, lg(0, 0, 0, 44, "ffb45d", "984123", "4a1e25", "1f1121"), r=8)
        line(-192, 6, 2120, 6, "ffeb94", 3.1)
        line(-290, 70, 2117, 70, "d09047", 8)
        rect(-260, 76, 2382, 68, "0b0e1c", 0.39)
        glow(1114, 3, 262, "ffa450", 0.53, 17)
        stroke("M631 87L730 124M664 86L683 92M618 94L650 107", "efa454", 1.8, 0.17)


def score_paper(t):
    with group(0, 0, 1, -7 + sin(t * 3.2) * 0.4):
        shape(
            "M-181-111Q-32-147-4-105Q46-151 194-118L179 127L-9 142L-178 130Z",
            lg(-179, 0, 194, -109, "d8a657", "fff2cd", "dda565", "fff0b2", "d6a15b"),
            "764847",
            3,
        )
        stroke("M-4-101L-9 134", "673c38", 4, 0.49)
        for n in range(2):
            for k in range(4):
                with group(-164 + 189 * n, -76 + 51 * k, 1, -4):
                    for j in range(5):
                        line(0, j * 5, 139, j * 5, "4b3440", 1.38, 0.71)
                    for j in range(9):
                        x = 13 + j * 14
                        y = 17 - 11 * sin(j * 0.8 + k)
                        oval(x, y, 4, 3, "4d3343")
                        line(x + 3, y, x + 3, y - 16, "4d3343", 1.7)


def home_boy(t):
    screen = t >= 17
    if screen:
        rise = smooth(t, 23.27, 24.08)
        look = anim(
            t,
            (17, 0.47),
            (19, 0.88),
            (19.73, 0.79),
            (19.84, -0.23),
            (20.06, -0.11),
            (20.31, 0.51),
            (21.85, 0.47),
            (23.47, 0.41),
            (23.69, 0.97),
            (24.76, 0.99),
            (25.11, 0.31),
            (26.18, 0.81),
            (27.79, 0.46),
            (28.3, 0.99),
            (29.1, 0.93),
            (29.6, 0.28),
            (30.33, 0.11),
            (30.57, 0.9),
            (32.9, 0.81),
        )
        down = anim(
            t,
            (17, 0.62),
            (18.71, 0.11),
            (19.73, 0.10),
            (19.82, 0.86),
            (20.09, 0.86),
            (20.27, -0.06),
            (23.6, 0.11),
            (23.83, -0.73),
            (24.87, -0.67),
            (25.35, 0.24),
            (27.7, 0.28),
            (28.4, -0.37),
            (29.4, -0.5),
            (31, -0.78),
        )
        tilt = anim(
            t,
            (17, 7),
            (18.67, 5),
            (19.47, 6),
            (20.07, 11),
            (20.57, 3),
            (23.5, 4),
            (23.94, -6),
            (24.64, -8),
            (25.45, 5),
            (30.75, -5),
            (32.38, -8),
        )
        return Acting(
            look,
            down,
            blink(t, 19.73, 23.64, 25.21, 28.4, 30.4),
            tilt,
            0.09 + 0.32 * rise,
            0.05 + 0.56 * rise + 0.19 * smooth(t, 20, 20.88),
            0.05 + 0.37 * bell(t, 23.82, 0.26),
            6 * bell(t, 25.15, 0.22),
            0,
            17 + 28 * bell(t, 19.95, 0.35),
        )
    glance = anim(
        t,
        (0, 0.38),
        (1.61, 0.5),
        (2.1, -0.1),
        (2.53, -0.2),
        (2.68, 0.78),
        (5.48, 0.91),
        (5.68, 0.11),
        (5.95, 0.77),
        (6.5, 0.86),
        (7.43, 0.72),
        (8.2, 0.12),
        (9.59, 0.15),
        (10.2, 0.86),
        (12.88, 0.84),
    )
    down = anim(
        t,
        (0, 0.62),
        (2.44, 0.94),
        (2.74, -0.45),
        (4.45, -0.41),
        (5.51, -0.54),
        (5.72, 0.11),
        (5.96, -0.56),
        (6.73, -0.72),
        (7.6, -0.27),
        (8.07, 0.97),
        (9.68, 0.74),
        (10.55, -0.35),
        (13.05, -0.59),
    )
    return Acting(
        glance,
        down,
        blink(t, 2.54, 5.59, 6.72, 8.06, 10.2, 11.82, 12.11),
        anim(
            t,
            (1.49, 7),
            (2.07, 14),
            (2.47, 12),
            (2.98, -5),
            (4.56, 0),
            (5.48, -4),
            (5.98, -9),
            (6.49, -12),
            (7.75, -4),
            (8.56, 7),
            (9.61, 7),
            (10.88, -8),
            (11.89, -11),
            (13.51, -6),
        ),
        0.21 + 0.19 * glance,
        anim(
            t,
            (1.68, 0.0),
            (2.42, -0.27),
            (3.16, -0.1),
            (5.61, 0.07),
            (6.41, 0.41),
            (6.94, 0.23),
            (9.56, 0.11),
            (10.91, 0.57),
            (11.81, 0.84),
            (12.2, 0.7),
            (12.54, 0.86),
            (13.56, 0.54),
        ),
        0.18 + 0.61 * bell(t, 2.51, 0.67) + 0.56 * bell(t, 5.93, 0.36),
        8 * bell(t, 2.36, 0.32) - 5 * bell(t, 5.93, 0.37) + 6 * bell(t, 11.83, 0.3),
        0,
        21 * sin(t * 0.8) + 6 * bell(t, 12.42, 0.21),
    )


def home_dad(t):
    look = anim(
        t,
        (0, 0.3),
        (1.95, 0.38),
        (2.57, 0.84),
        (3.57, 0.85),
        (4.52, 0.89),
        (5.71, 0.71),
        (6.38, 0.98),
        (7.5, 0.88),
        (7.69, 0.29),
        (9.77, 0.32),
        (10.1, 0.93),
        (11.75, 0.69),
        (12.28, 0.94),
        (20, 0.11),
        (24, 0.22),
        (29.19, 0.83),
        (29.84, 0.41),
        (30.15, 0.21),
        (30.78, 0.65),
        (32.54, 0.94),
    )
    return Acting(
        look,
        0.68 - 0.59 * look,
        blink(t, 3.44, 5.06, 6.84, 7.79, 10.21, 11.51, 11.88, 29.96, 32.31),
        anim(
            t,
            (1.51, 5),
            (2.71, 0),
            (3.79, -4),
            (4.41, 1),
            (4.82, -3),
            (6.28, -5),
            (7.02, 3),
            (7.36, -1),
            (8.03, 11),
            (9.65, 9),
            (10.21, -1),
            (10.96, -6),
            (11.76, -2),
            (12.02, -6),
            (12.35, 1),
            (13.01, -3),
            (24, 8),
            (29.93, 6),
            (31, -4),
            (32.2, -2),
        ),
        0.22 * look,
        0.17
        + 0.18 * bell(t, 4.35, 0.46)
        + 0.31 * bell(t, 7.12, 0.57)
        + 0.54 * bell(t, 11.39, 1.14)
        + 0.46 * smooth(t, 29.33, 31.92),
        0.06 + 0.37 * bell(t, 4.79, 0.45) + 0.31 * bell(t, 30.8, 0.83),
        6 * bell(t, 4.3, 0.22)
        + 7 * bell(t, 7.06, 0.21)
        - 9 * bell(t, 10.82, 0.27)
        + 5 * sin(t * 14) * bell(t, 12, 0.49),
        0,
        18 + 23 * bell(t, 7.95, 0.66) + 18 * bell(t, 11.54, 0.8),
    )


def kid_angle(t):
    # Take focus from the stopped keys to Evan, then wait for his answer.
    joke = t > 5
    u = ramp(t, 5.41 if joke else 1.83, 6.98 if joke else 3.6)
    v = smooth(t, 1.81, 2.37)
    x = 505 - 51 * u if joke else 362 + 23 * u
    y = 128 - 36 * u if joke else 162 - 168 * (1 - v)
    s = 1.17 + 0.11 * u if joke else 0.927 + 0.084 * u
    interior(t, -186 + 64 * u, 1.61, 6)
    glow(259, 113, 555, "f79349", 0.31)
    with group(x, y, s):
        boy(t, home_boy(t), lips("young", t))
    with layer(blur=6):
        piano_lid(t, -56 * u, 699 + 234 * (1 - v), 1.2)
        with group(1361 - 73 * u, 670 + 192 * (1 - v), 1.27):
            score_paper(t)
    glow(632, 630, 473, "ff9c4e", 0.123)
    if joke:
        with layer(blur=13), group(1928 - 55 * u, 29, -1.37, sy=1.37):
            dad(t, home_dad(t))
        rect(1331, 0, 269, 800, lg(1330, 200, 1600, 190, "170f1a00", "271324d2"))
    dust(t)


def dad_angle(t):
    which = 0 if t < 6 else (1 if t < 9 else 2)
    u = ramp(t, *[(3.21, 5.80), (6.68, 8.60), (9.72, 11.66)][which])
    x = [1368 - 18 * u, 1307 + 29 * u, 1352 - 19 * u][which]
    y = [127 - 34 * u, 80 - 23 * u, 62 - 21 * u][which]
    s = [0.90 + 0.065 * u, 1.1 + 0.106 * u, 1.21 + 0.084 * u][which]
    interior(t, 189 + 24 * u, 1.67, 6)
    with group(x, y, -s, sy=s):
        chair_back()
        dad(t, home_dad(t), lips("dad", t))
        chair_front()
    glow(1428, 204, 466, "ffae54", 0.37)
    glow(655, 317, 412, "9acbff", 0.15)
    if which != 1:
        with layer(blur=14), group(-454 + 82 * u, 200 - 21 * u, 1.61):
            boy(t, home_boy(t))
        rect(0, 0, 393, 800, lg(45, 5, 371, 75, "130d1ecf", "11132900"))
    with layer(blur=7):
        piano_lid(t, 0, 734, 1)
    dust(t)


def pair(t):
    pc = t >= 24
    z = ramp(t, 29.2 if pc else 11.35, 32.45 if pc else 13.21)
    interior(t, 28 - 48 * z, 1.15, 1.86)
    if pc:
        rect(0, 658, 1600, 142, lg(795, 659, 810, 800, "241829", "573139", "2a1625"))
        for j in range(4):
            line(0, 666 + 41 * j, 1600, 666 + 41 * j, "1b1124", 4, 0.68)
        for j in range(18):
            line(195 + j * 72, 659, -91 + j * 110, 800, "241526", 3, 0.61)
        oval(1243 - 32 * z, 756, 393, 36, "100f1d", 0.89, 14)
        oval(1319 - 31 * z, 754, 122, 10, "080f1a", 0.92, 3)
        rect(0, 712, 839, 88, lg(0, 712, 1, 784, "ffa757", "763229", "351924"), r=6)
    s = 0.517 if pc else 0.637
    with group(1367 - 31 * z, 96 if pc else 137, -s, sy=s):
        chair_back()
        dad(t, home_dad(t), lips("dad", t), False, 0.41 if pc else 0.08)
        legs()
        chair_front()
        resting_hand(t)
    with group(302 + 24 * z, 170 if pc else 209, 0.62):
        boy(t, home_boy(t), lips("young", t), blue=0.69 if pc else 0.1)
    glow(613, 387, 336, "ff8f43", 0.11)
    if pc:
        with layer(blur=5), group(-137, 589, 1.4, -7):
            rect(0, 0, 581, 467, lg(0, 121, 406, 358, "51323b", "695454", "a47656"), r=41)
            rect(364, 0, 241, 494, lg(357, 0, 573, 219, "564249", "312839", "826a56"), r=21)
            for i in range(8):
                rect(373, 54 + i * 11, 95, 5, "181c2d", r=2)
        glow(641, 546, 361, "8cf2ff", 0.32)
    else:
        with layer(blur=2.1):
            piano_lid(t, 0, 670 + 14 * z, 0.92)
            with group(787 - 60 * z, 623, 0.87):
                score_paper(t)
    dust(t, 85, 29 * z)
