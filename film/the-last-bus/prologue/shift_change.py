"""The phone changes hands. Match Evan's glasses across a cut of many years."""

from math import sin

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
    north,
    outline,
    oval,
    pulse,
    ramp,
    rect,
    ring,
    shape,
    smooth,
    stroke,
    text,
)
from lead import face, hoodie
from oncall import tabletop
from rain import monitor, office
from shift import seat, shoulders
from team import colleague

from .keepsakes import star
from .light import dust, flare
from .script import TITLE, lips


def engineer(t):
    tilt = anim(
        t,
        (79.22, -6),
        (79.56, -4),
        (79.92, -2),
        (80.21, 1),
        (80.52, -6),
        (80.99, -3),
        (81.91, 7),
        (84.48, 5),
        (85.4, 4),
        (86.39, 7),
        (86.93, 1),
        (87.41, 4),
        (88.04, 0.7),
        (88.7, -4),
        (89.58, -5),
        (91.32, 1),
        (91.84, 5),
        (92.15, -2),
        (92.42, -4),
        (92.83, -2),
        (93.47, -3),
    )
    turn = anim(
        t,
        (79.36, 0.22),
        (79.67, -0.13),
        (80.02, 0.11),
        (80.53, 0.58),
        (81.09, 0.49),
        (82.05, -0.16),
        (85.53, 0.61),
        (86.13, -0.12),
        (87.1, -0.24),
        (88.13, -0.26),
        (88.64, 0.41),
        (89.79, 0.52),
        (91.55, 0.26),
        (91.78, -0.11),
        (92.19, 0.59),
        (93.31, 0.63),
    )
    look = anim(
        t,
        (79.3, 0.51),
        (79.62, -0.31),
        (79.83, 0.93),
        (81.06, 0.76),
        (81.62, 0.17),
        (85, 0.87),
        (86.17, -0.48),
        (86.91, -0.23),
        (87.67, 0.21),
        (88.21, 0.17),
        (88.44, 0.95),
        (89.41, 0.84),
        (91.51, 0.64),
        (91.63, 0.22),
        (91.94, 0.89),
        (92.4, 0.74),
        (93.55, 0.78),
    )
    dy = anim(
        t,
        (79.4, -0.11),
        (79.61, 0.27),
        (79.87, -0.53),
        (80.69, -0.4),
        (81.01, -0.21),
        (81.27, 0.81),
        (85, -0.33),
        (86.19, 0.62),
        (87.31, 0.45),
        (88.24, 0.49),
        (88.45, -0.22),
        (89.62, -0.34),
        (91.35, -0.21),
        (91.61, 0.71),
        (91.95, -0.23),
        (93.38, -0.31),
    )
    inhale = 3.1 * sin(1.61 * t) + 8 * bell(t, 85.44, 0.41) + 9 * bell(t, 91.91, 0.31)
    lean = 8 * sin(t * 2) + 12 * smooth(t, 85, 88) + 16 * smooth(t, 91.41, 92.21)
    smile = anim(
        t,
        (79.41, 0.34),
        (79.78, 0.13),
        (80.5, 0.23),
        (81.3, 0.07),
        (86.17, 0.03),
        (87.23, -0.12),
        (88.46, -0.1),
        (89.62, 0.05),
        (92.46, 0.11),
        (93.25, 0.26),
    )
    worry = (
        0.13
        + 0.31 * bell(t, 85.98, 0.46)
        + 0.64 * bell(t, 87.81, 0.94)
        + 0.34 * bell(t, 89.28, 0.47)
        + 0.26 * bell(t, 91.96, 0.33)
    )
    lids = blink(t, 79.37, 80.22, 81.19, 85.44, 87.42, 88.31, 90.16, 91.78)
    op, roundness = lips("evan", t)
    with group(lean, 458 - inhale, 1, lean * 0.067, pivot=(0, 458)):
        hoodie(t)
        with group(
            176 + turn * 28,
            409 - inhale * 0.39 + 4 * op + 2.8 * sin(3.04 * t),
            1 + 0.076 * turn,
            tilt,
            sy=1,
            pivot=(176, 409),
        ):
            face(
                t,
                op,
                roundness,
                lids,
                (look, dy),
                smile,
                worry,
                turn,
                0.55 + 0.34 * pulse(t, 85.5, 86.8, 88.4, 89.06),
            )
            # A faint echo of the wired glass and the gym door interrupts
            # the row of green lights. Leave the pupil completely uncovered.
            memory = pulse(t, 87.21, 87.88, 88.35, 88.82)
            if memory:
                with group(22 * turn - 9 * max(turn, 0), 0):
                    for q, x, y, k in [(0, 225, 263, 1), (1, 373, 254, 0.72)]:
                        with (
                            group(x, y, k, -5),
                            clip("M-63-6L62-7Q61 40 0 40Q-54 37-63-6Z"),
                            layer(a=memory * 0.64),
                        ):
                            rect(
                                -80,
                                -7,
                                178,
                                66,
                                lg(-18, -10, 12, 28, "16233800", "18384e", "a76744"),
                                0.77,
                            )
                            for j in range(10):
                                xx = -91 + 22 * j + 7 * sin(t * 3)
                                line(xx, -6, xx + 44, 45, "f8cc8d", 1.5, 0.68)
                                line(xx, -6, xx - 44, 45, "fada84", 1.5, 0.69)
                            with group(1, 13, -1, 0, sy=1):
                                rect(-26, -13, 52, 25, "f3d19e", 0.9, 2)
                                text("GYM", 0, 5, 16, "263649", "sans", 800, "center")
                        glow(x, y, 66, "ffce7a", 0.27 * memory)


def evan_close(t):
    first = t < 83
    last = t > 91
    u = ramp(t, *((79.36, 81.21) if first else ((91.81, 93.49) if last else (86.38, 90.05))))
    z = smooth(u, -0.1, 1.11)
    if first:
        x = 414 - 89 * z
        y = -40 + 144 * z
        scale = 1.571 - 0.608 * z
    elif last:
        x = 457 - 64 * z
        y = 31 - 102 * z
        scale = 1.28 + 0.252 * z
    else:
        x = 451 - 93 * z
        y = 57 - 161 * z
        scale = 1.184 + 0.517 * z
    with layer(blur=3.5 + 1.32 * scale), camera(609 + 39 * z, 375, 1.55 + 0.24 * scale):
        office(t, 0.54)
    with group(x - 231 * scale, y - 173 * scale, scale):
        seat()
    with group(x, y, scale):
        engineer(t)
    glow(x + 94 * scale, y + 189 * scale, 422, "f9a766", 0.17)
    glow(x + 523 * scale, y + 309 * scale, 480, "6abed1", 0.22)
    if first:
        with group(227 - 254 * z, 32):
            shoulders(t, False)
    elif not last:
        with group(1713 - 74 * z, 216 + 77 * z, -1, sy=1):
            monitor()
    else:
        dust(t, 25, 25 * u)
    rect(0, 0, 1600, 800, lg(141, 73, 1600, 119, "1013278f", "120e2100", "000d2200", "06122577"))


def supervisor(t):
    last = t > 87
    u = ramp(t, *((89.71, 91.49) if last else (82.72, 85.22)))
    z = 1.22 + 0.176 * u if last else 0.967 + 0.096 * u
    tt = 33.18 + 2.05 * u if last else 5.77 + 2.99 * u
    with layer(blur=3.71 + 0.79 * u), camera(870 - 21 * u, 411, 1.54 + 0.055 * u):
        office(t, 0.23)
    with group(
        1324 - 44 * u if last else 1251 + 39 * u, 46 - 71 * u if last else 97 - 34 * u, -z, sy=z
    ):
        colleague(True, tt, lips("mark", t))
    glow(1353, 269, 492, "fbb05a", 0.25)
    glow(493, 573, 391, "65d8db", 0.18)
    with group(-336 if last else -38, 0):
        shoulders(t, True)


def handset(t):
    # The quiet screen of the same handset later used to answer Maya.
    rect(-266, -488, 529, 992, lg(-261, -464, 262, 82, "bf975f", "31424a", "081323", "395769"), r=82)
    rect(-270, -323, 10, 106, "5e6c71", r=4)
    rect(259, -245, 9, 132, "0a1423", r=4)
    rect(-259, -495, 518, 989, "071224", r=79)
    outline(-255, -490, 509, 980, "526677", 2, 0.91, 76)
    outline(-260, -495, 520, 990, "f5bd80", 2.5, 0.64, 77)
    rect(-238, -473, 476, 944, lg(0, -435, 51, 416, "244453", "1d5360", "143148", "141d34"), r=62)
    rect(-81, -461, 162, 31, "060e1e", r=17)
    rect(-52, -450, 87, 9, "172139", r=5)
    oval(58, -446, 8, 8, "132841")
    oval(56, -447, 3, 3, "619ebc")
    text("19:01", -185, -432, 23, "f4f7e0", "sans", 620)
    outline(144, -445, 38, 17, "e6f3e8", 2, 0.96, 4)
    rect(147, -442, 29, 11, "e5f8e9", r=3)
    for j in range(4):
        rect(104 + j * 8, -431 - j * 4, 5, 4 + j * 4, "dfefde", r=2)
    for q in (0, 0.5):
        a = ((t - 80) * 0.6 + q) % 1
        ring(0, -271, 76 + a * 104, 76 + a * 104, "8ce4b5", 2.5, (1 - a) * 0.64)
    glow(0, -269, 196, "7aeebe", 0.27 + 0.05 * sin(t * 3))
    north(0, -271, 61, "8af2c8")
    text("NORTHSTAR", 0, -141, 31, "ffdb9f", "sans", 700, "center", 6.4)
    text("All systems OK", 0, -54, 56, "d6ffe2", "sans", 680, "center", -2.1)
    for j, name in enumerate(["Search", "Messages", "Alerts"]):
        y = 35 + j * 108
        rect(-199, y - 42, 398, 94, "092538", 0.83, 18)
        text(name, -162, y + 16, 39, "e7f3ea", "sans", 560)
        glow(146, y, 65, "54ff97", 0.45)
        oval(146, y, 21, 21, "63f3a1")
        ring(146, y, 25, 25, "7ef7bd", 2, 0.51)
        stroke(f"M135 {y}l8 8 15-17", "0d4351", 4.8)
    text("ON CALL", 0, 401, 33, "7cdfbc", "sans", 700, "center", 4.7)
    rect(-72, 441, 144, 8, "d3e7ec", r=5)


def palm(t, mark):
    # Partial hand above the edge of the phone. The thumb is on the rim,
    # the other fingers and the pads sit outside the glass.
    skin = ["a54d3a", "d88156", "71383a"] if mark else ["df8469", "ffc49c", "ac5452"]
    a, b, c = skin
    oval(124, -44, 184, 220, "081325", 0.71, 21)
    for j in range(4):
        with group(31 + j * 18, -94 + 76 * j, 1, 10 - 8 * j):
            length = [97, 123, 99, 64][j]
            with group(length, 0):
                shape(
                    "M0-35Q44-26 80 19L60 64L-20 31L-87 35Q-115 9-87-8Q-58-33 0-35Z",
                    lg(-21, -33, 4, 38, b, a, c),
                    "462336",
                    4,
                )
                stroke("M-74-9L-37-24M-26-20L-12-20", "ffce90", 5, 0.81)
                stroke("M-26-13Q-34 3-32 14", "753740", 3)
    shape(
        "M143-135Q177-198 270-167L437-93L739-59V322L316 224Q251 221 188 180L134 135L191 17L210-3Z",
        lg(267, -121, 201, 178, b, a, c),
        "442037",
        5,
    )
    thumb = "M249 41Q208-75 157-83L-59-64Q-119-52-92-3Q-48 30 124 22Q175 63 205 96Z"
    fill(thumb, lg(31, -67, 59, 42, b, a, c))
    stroke("M213-49Q176-96 87-80L-67-64Q-117-46-90-4Q-76 18 24 21H124Q143 39 176 69", "572439", 5)
    shape(
        "M-63-55Q-20-66 1-55L11-17Q-13 4-69-6Q-88-27-63-55Z",
        lg(-40, -60, -7, -4, "ffd6a0", "cf7d65"),
        "8a4748",
        2.7,
    )
    stroke("M-66-45Q-47-55-24-52", "fff1bf", 5, 0.84)
    stroke("M70-45Q63-24 73-5M83-53Q75-33 87-8M150-51Q171-44 177-38", "844244", 3.6)
    glow(-48, -46, 90, "fadb9f", 0.13)
    with group(392, 67, 1, 7):
        rect(-47, -187, 668, 437, "16343e" if mark else "182339", r=31)
        rect(-26, -176, 53, 417, "577371" if mark else "30445a", r=5)
        line(1, -166, 1, 233, "79a79c", 4, 0.79)


def transfer(t):
    pickup = t > 90
    detail = 84 < t < 90
    u = ramp(t, *((91.22, 92.13) if pickup else ((84.97, 86.54) if detail else (80.99, 82.98))))
    place = smooth(t, 80.89, 81.53)
    take = smooth(t, 91.46, 92.04)
    if detail:
        cx, cy, z = 1037 + 19 * u, 429 + 28 * u, 1.47 + 0.26 * u
    elif pickup:
        cx, cy, z = 991 - 139 * u, 401 + 43 * u, 1.211 + 0.1 * u
    else:
        cx, cy, z = 689 + 123 * u, 406 - 19 * u, 1.012 + 0.047 * u
    with camera(cx, cy, z, -2.31 + 3.46 * u):
        table()
        start = 1 - place
        angle = 6.3 - 7 * start + 11 * take
        x = 1070 + 681 * start - 143 * take
        y = 404 - 54 * start + 591 * take + 7 * bell(t, 81.48, 0.043)
        glow(x, y, 411, "67f3cb", 0.18)
        with group(x, y, 0.768 + 0.04 * take + 0.06 * start, angle):
            rect(-252 + 45 * take, -453 + 58 * take, 537, 968, "050b17", 0.87, 82, 14 + 11 * take)
            handset(t)
            if t < 83.02:
                away = smooth(t, 81.52, 82.15)
                with group(259 + 577 * away, -74 - 73 * away, 1, 16 * away):
                    palm(t, True)
            if pickup:
                reach = smooth(t, 91.19, 91.58)
                with group(228 + 197 * (1 - reach), 203 + 394 * (1 - reach), 1, 36 - 10 * take):
                    palm(t, False)
        glow(1132, 61, 513, "ffd487", 0.1)
    rect(0, 0, 1600, 800, lg(0, 74, 1600, 0, "0b183176", "06112700", "000d1800", "07132163"))


def close(t):
    u = ramp(t, 93.24, 96.55)
    show = smooth(t, 93.21, 93.86)
    with camera(776 + 17 * u, 416 + 13 * u, 1.13 + 0.05 * u, -2.96 + 1.11 * u):
        table()
    rect(0, 0, 1600, 800, lg(243, 18, 1369, 211, "10122311", "06162820", "0c1e30e0", "071326fa"))
    glow(331, 432, 566, "f7ba63", 0.23)
    flare(571 + 86 * u, 311 - 32 * u, 261, 0.27 + 0.18 * sin(t * 4))
    with layer(show), group(1170 - 13 * u, 384 + 16 * (1 - show)):
        text(TITLE, 0, 31, 103, "fff0d0", "display", 550, "center", -2.2)
        line(-141, 94, -24, 94, "fbc679", 2, 0.53)
        north(0, 94, 15, "ffd184")
        line(24, 94, 141, 94, "fbc679", 2, 0.53)
        text(
            "You’re Evan. You’re on call.",
            0,
            171,
            42,
            "ffdb9e",
            "sans",
            550,
            "center",
            a=smooth(t, 93.68, 94.16),
        )
    dust(t, 79, 46 * u)


def table():
    tabletop()
    # Childhood star on a scrap of his old notebook, still in his work bag.
    with group(588, 206, 1, 9):
        rect(-94, -81, 200, 159, "0b1725", 0.48, 5, 7)
        rect(-95, -85, 188, 149, "eac887", r=3)
        for j in range(6):
            line(-91, -57 + j * 20, 92, -57 + j * 20, "647385", 2, 0.52)
        star(0, -6, 48)
        with group(5, -73, 1, 1):
            rect(-39, -22, 94, 37, "fff6bf", 0.52)
