"""North Pier. The bus moves in world space, as do its lights, wheels and rain spray."""

from math import cos, pi, sin
from random import Random

from ink import (
    W,
    bell,
    clip,
    fill,
    glow,
    group,
    lg,
    line,
    outline,
    oval,
    poly,
    ramp,
    rect,
    ring,
    setpiece,
    shape,
    smooth,
    star,
    stroke,
    text,
)
from people import adult, sami
from rain import rain, ripples, skyline, window_water
from shoes import sneaker


def roads():
    rng = Random(775)
    setpiece(skyline)
    # The elevated line behind the bus depot.
    rect(0, 481, W, 150, lg(0, 481, 0, 612, "10233a", "14394a"))
    for p in range(-60, 1601, 137):
        rect(p, 493, 117, 110, "1a4254")
        line(p, 497, p + 82, 590, "102c3c", 9)
        line(p + 40, 564, p + 112, 497, "142c40", 6)
    for p in range(0, 1601, 35):
        line(p, 451, p, 481, "13293d", 3)
    line(0, 451, 1600, 451, "0b2336", 4)
    rect(0, 472, 1600, 5, "57858c")
    for j in range(8):
        x = 6 + 231 * j
        line(x, 490, x, 371, "102237", 5)
        line(x, 376, x + 46, 373, "123043", 8)
        star(x + 39, 376, 45, "f5b358", 0.88)
    # Wires overhead, a sodium lamp, transformer and service loops.
    for offset in (0, 17, 57):
        with group(0, offset):
            stroke("M-96 -3Q82 49 335 26Q757 203 1652-98", "091726", 2 if offset else 4)
    for x in [745, 756, 1055, 1068]:
        with group(x, 102 if x < 900 else 84, angle=5 if x > 900 else -6):
            rect(-2, -5, 5, 36, "112336")
    rect(324, -2, 21, 611, lg(324, 0, 345, 0, "071523", "0e2537", "1f4152"))
    for y in [14, 42, 70, 137, 342, 396, 415, 456]:
        rect(319, y, 30, 8, "102236")
        line(333, y, 348, y, "557881", 1.5)
    rect(292, 69, 92, 14, "0d1b2b")
    for x in [300, 332, 372]:
        rect(x, 41, 6, 29, "0c1c30")
        for y in [43, 50, 57]:
            rect(x - 4, y, 14, 4, "162a38")
    stroke("M339 288Q355 100 435 100H529", "0c1c2d", 11)
    stroke("M349 208Q363 100 433 98H509", "4f7888", 2)
    fill("M444 101L453 91L540 91L562 107L557 117H452Z", "112334")
    rect(467, 113, 80, 9, "fff2c4", r=4)
    fill("M465 118L546 118L740 605L251 608Z", lg(500, 111, 500, 600, "ffb96855", "ffd27209"))
    star(508, 116, 224, "ffb453", 0.87)
    star(508, 118, 87, "ffe3a0", 0.83)
    # Receding safety rail and the fence behind the stop.
    for x in range(0, 1600, 132):
        rect(x, 537, 11, 72, "0c2133", r=3)
    for y in [537, 562, 580]:
        rect(0, y, 1600, 8, "122335")
        line(0, y, 1600, y, "597881", 1.8)
    rect(0, 594, 1600, 38, lg(0, 594, 0, 632, "213b4a", "4a6567", "122234"))
    rect(0, 632, 1600, 168, lg(0, 632, 0, 800, "0a1a29", "295363", "0c192c"))
    line(0, 632, 1600, 632, "7daeaf", 3)
    # Ragged, broken ribbons of reflected colour.
    for x, w, col in [
        (77, 40, "81cbd5"),
        (268, 42, "e88e54"),
        (505, 82, "ffb54d"),
        (797, 85, "58c6d5"),
        (938, 96, "e58a40"),
        (1108, 86, "ffad51"),
        (1255, 89, "ffbd5a"),
        (1360, 34, "875739"),
        (1423, 84, "ffd275"),
        (1588, 66, "43829d"),
    ]:
        glow(x, 633, w, col, 0.4, 307)
        for i in range(100):
            y = rng.uniform(633, 806)
            px = rng.gauss(x, w * 0.51)
            g = rng.uniform(0.13, 0.43) * max(0, 1 - abs(px - x) / w)
            line(px, y, px + rng.random() * 47, y, col, rng.uniform(0.4, 3.6), g)
    for i in range(300):
        x = rng.uniform(-80, 1610)
        y = rng.uniform(636, 804)
        line(
            x,
            y,
            x + rng.uniform(5, 120),
            y + rng.uniform(-0.5, 0.8),
            "0e1f33",
            rng.uniform(1, 4),
            rng.uniform(0.11, 0.52),
        )
    for x in range(40, 1650, 360):
        fill(poly([(x, 743), (x + 132, 743), (x + 156, 750), (x + 10, 750)]), "efc774", 0.44)
    rect(0, 620, 1600, 11, "0a1725")
    for x in range(2, 1600, 115):
        rect(x, 618, 66, 7, "d49c49", 0.7)
    glow(522, 488, 391, "eb9851", 0.25)
    glow(80, 393, 295, "367899", 0.46)


def wayfinding(x, y, sc=1):
    with group(x, y, sc):
        oval(0, 0, 38, 38, "101c2c")
        ring(0, 0, 36, 36, "efc079", 3)
        rect(-19, -21, 38, 38, "f8daad", r=7)
        rect(-15, -12, 30, 15, "183044", r=2)
        rect(-6, -18, 12, 3, "183044", r=1)
        for i in [-11, 11]:
            oval(i, 10, 3, 3, "183044")
            rect(i - 4, 14, 8, 9, "f8daad", r=3)


def shelter():
    # An old enamel fascia, steel arches and gold pools under the canopy.
    rect(784, 253, 743, 344, lg(790, 298, 1499, 595, "1f5960", "334854", "122739", "405765"), 0.78)
    rect(793, 262, 731, 336, lg(917, 252, 899, 589, "fdab51ad", "f2a05932", "1c253378"))
    rect(801, 274, 725, 323, "163043", 0.18)
    for x in [798, 932, 1152, 1368, 1514]:
        rect(x, 240, 12, 365, "0f2031")
        rect(x + 11, 261, 4, 342, "b97e48")
    for y in [329, 458, 493, 557]:
        line(794, y, 1525, y, "0f2337", 6)
        line(795, y - 3, 1523, y - 3, "eda44d", 1.5, 0.63)
    for x in [808, 1161, 1380]:
        with clip((x, 260, 99 if x != 1161 else 202, 335)):
            fill(poly([(x + 70, 259), (x + 156, 260), (x - 26, 594), (x - 129, 593)]), "ecba85", 0.075)
    for x in [750, 1530]:
        rect(x, 226, 21, 389, "0c1c2d")
        rect(x + 15, 254, 6, 352, "44606a")
        rect(x - 9, 576, 40, 35, "101f2a", r=4)
        rect(x - 4, 592, 34, 2, "c78546")
        for y in (295, 462, 552):
            oval(x + 10, y, 3, 3, "617684")
    # Enamel route board and fare map, tacked notes.
    rect(829, 348, 80, 111, "0c2632", r=3)
    rect(833, 352, 72, 103, "c0bc94")
    rect(835, 353, 68, 17, "476b71")
    for y in range(398, 452, 8):
        line(840, y, 898, y, "667674", 2, 0.73)
    for a, b in [(846, "4"), (866, "9"), (886, "12")]:
        rect(a - 7, 377, 15, 14, "93523a", r=2)
        text(b, a, 388, 9, "f3daa0", "sans", 700, "center")
    rect(1397, 331, 98, 173, "152536", r=5)
    rect(1402, 336, 88, 162, "e2c998")
    rect(1402, 336, 88, 19, "435969")
    text("PIER LOOP", 1445, 349, 9, "eddfa9", "narrow", 700, "center", 1)
    stroke("M1416 470V426L1442 398V378H1471V410L1426 452V480", "5b8183", 3)
    stroke("M1415 390H1460V456H1480", "a25639", 4)
    for a, b in [
        (1416, 470),
        (1416, 448),
        (1442, 398),
        (1442, 378),
        (1471, 378),
        (1471, 409),
        (1426, 455),
        (1426, 480),
        (1417, 390),
        (1460, 390),
        (1460, 455),
    ]:
        oval(a, b, 3.4, 3.4, "614534")
        oval(a, b, 2.2, 2.2, "fff5d9")
    # Roof is built from folded metal with collected water on its front lip.
    shape(
        "M710 205L752 178H1540L1587 205V227H710Z",
        lg(0, 177, 0, 222, "517481", "173448", "091b2e"),
        "0a1b2c",
        4,
    )
    rect(710, 206, 877, 5, "4a747a")
    rect(723, 221, 851, 48, "0b1a2b")
    rect(743, 219, 811, 42, lg(921, 215, 921, 273, "2a4050", "0c1b2c"), r=4)
    rect(713, 264, 871, 6, "b57340")
    text("NORTH PIER", 1156, 253, 30, "ffe1a4", "narrow", 650, "center", 9)
    for a, b in [(779, 997), (1306, 1523)]:
        line(a, 238, b, 238, "eda85b", 2, 0.55)
    # Warm flicker held in the glass.
    for x in [868, 1100, 1384]:
        rect(x - 74, 270, 141, 7, "fff4b5", r=2)
        fill(
            poly([(x - 61, 275), (x + 61, 275), (x + 223, 609), (x - 206, 609)]),
            lg(0, 275, 0, 614, "ffbd573b", "f99d4712"),
        )
        glow(x, 274, 229, "ffa849", 0.86)
        glow(x, 274, 99, "ffdd87", 0.9, 48)
        glow(x, 312, 292, "ffb248", 0.29, 314)
    # Timbers, bolts and end supports on the seat.
    oval(1145, 604, 267, 12, "061322", 0.74, 5)
    for x in [986, 1301]:
        rect(x - 4, 451, 15, 155, "0c192a", r=4)
        rect(x - 15, 597, 37, 9, "14263c", r=2)
    for y in [459, 478, 497, 516, 535]:
        rect(943, y, 395, 15, lg(1013, y, 1013, y + 15, "b46b43", "6f3733", "362634"), r=4)
        rect(946, y + 1, 391, 2, "d7995e", 0.78)
        for x in [986, 1303]:
            oval(x, y + 7, 2, 2, "241d2b")
    rect(938, 537, 405, 14, "2d202b", r=4)
    for x in [941, 1324]:
        stroke(poly([(x, 535), (x, 506), (x + 17, 506), (x + 17, 534)], False), "0e1a2a", 6)
    rect(677, 318, 12, 293, "0c2036")
    rect(686, 334, 3, 270, "89a8a4")
    rect(664, 599, 39, 12, "0a1828", r=3)
    wayfinding(683, 301, 1.17)
    rect(647, 351, 72, 43, "112237", r=6)
    outline(648, 352, 70, 41, "ffc578", 2, r=6)
    text("12", 683, 384, 35, "fbd599", "narrow", 650, "center")
    # A waste bin with a single reflection.
    rect(788, 517, 51, 90, "101f2c", r=6)
    rect(783, 510, 61, 13, "273541", r=4)
    for x in range(795, 834, 8):
        rect(x, 531, 2, 61, "566664", 0.7)
    line(787, 512, 840, 512, "bc8857", 2)
    glow(1137, 427, 408, "ff923b", 0.18)


def holdall(x, y, scale):
    with group(x, y, scale):
        oval(16, 4, 73, 7, "040f1f", 0.83, 5)
        stroke("M-11 -72Q-15 -153 16 -154Q42 -155 51 -81", "112332", 10)
        shape(
            "M-57-13L-50-83Q-46-113-16-114H55Q80-113 86-73L92-18Q96-3 79 0H-48Q-59-3-57-13Z",
            lg(-4, -119, 47, -4, "e3aa65", "9b422d", "422331"),
            "101a2b",
            4,
        )
        stroke("M-33-109L-25-16H53L49-110", "592d2c", 10)
        stroke("M-43-84H79M-46-79H75", "e8975a", 2)
        rect(-2, -65, 29, 18, "e1ae68", r=3)
        for strap in [-33, 57]:
            rect(strap, -92, 8, 94, "18202a", 0.61)
        stroke("M81-51Q115-89 105-34", "183042", 6)


def seated():
    """Wet boots, legs and the visible fold of the coat under the quilt."""
    oval(1082, 535, 103, 9, "0a1524", 0.93, 4)
    oval(1214, 533, 68, 10, "0b1525", 0.78, 4)
    for x, sign in [(1112, 1), (1049, -1)]:
        oval(x + sign * 8, 603, 35, 7, "0f1220", 0.91, 3)
        with group(x, 595, sign, sy=1):
            shape(
                "M-26-101 Q-29-112-3-113Q29-108 25-80L16-23L-10-17L-24-72Z",
                lg(-23, -65, 25, -68, "0f1828", "28384b", "17283c", "405060"),
                "101b2b",
                1.6,
            )
            fill("M-22-71L9-75L-9-68L6-65L-19-64L-21-57Q-10-58 14-50L-3-47L-13-42Z", "0b182a", 0.69)
            stroke("M19-81L12-52L11-23", "849899", 1.23, 0.54)
            shape(
                "M-16-36L16-39Q20-21 31-17Q55-11 49 6Q24 10-15 7L-19-1Z",
                lg(-9, -23, 35, -4, "182537", "101827", "334152", "102032"),
                "081421",
                1.8,
            )
            fill("M-19 0Q6 4 49-1V7Q21 11-17 7Z", "0a111c")
            stroke("M-16 1Q21 4 48 0", "926049", 1.7)
            stroke("M-16-34L15-37L19-23M27-16Q42-13 46-9", "b98056", 1.2, 0.74)
            stroke("M11-24L22-28M15-19L25-23M19-15L28-18", "805544", 1.6)
            oval(37, -6, 5.5, 1.2, "aed4d0", 0.37)
    # Seated hips and knees support the sleeping child.
    shape(
        "M994 489Q1031 462 1092 491L1106 524L1058 533Q1003 549 994 520Z",
        lg(999, 479, 1020, 532, "274958", "183147", "0a1c2b"),
        "102131",
        1.1,
    )
    for x in [1192, 1224]:
        with group(x, 519):
            shape(
                "M-12 24L-14 0Q-14-11-7-14L19-24L40-4Q27 17 11 18L9 28Z",
                lg(-10, -16, 3, 18, "384c5a", "22364b", "101d2a"),
                "142335",
                1.5,
            )
            stroke("M-12-1Q-7-9 4-9L13-3", "68919e", 1.6, 0.69)
            stroke("M-10 14L9 10M-10 20L6 16", "0a182a", 1.5, 0.8)


def family(t, light=0.6, cast=None):
    seated()
    for i, x in enumerate([1192, 1224]):
        with (
            group(
                x,
                520,
                -0.148,
                angle=3 + sin(t * 2.65 + 0.8 * i) * 5 * (1 - smooth(t, 75, 78)),
                sy=0.148,
            ),
            group(0, 383),
        ):
            sneaker(t + i * 0.08, i == 0, False)
    with (
        clip(
            "M912 292H1207V484L1176 502Q1140 512 1118 519Q1084 524 1059 514Q1053 527 998 529L955 530L912 506Z"
        ),
        group(1033, 317, 0.204),
    ):
        if cast:
            cast[0](t)
        else:
            adult(t, look=(0.82, 0.6), tilt=10, light=light)
    # The lower edge of the quilt rounds over her knees.
    fill(
        "M1072 505Q1092 512 1127 504L1150 494Q1145 518 1126 523Q1099 530 1070 518Z",
        lg(1109, 505, 1109, 525, "46273e00", "3b253a", "24192a"),
    )
    stroke("M1070 518Q1116 539 1147 506", "19172a", 1.1, 0.77)
    stroke("M1077 516Q1105 528 1132 516", "87576b", 1.28, 0.56)
    with (
        clip("M1138 323H1350V490Q1271 535 1228 523Q1198 526 1168 507H1138Z"),
        group(1259, 364, -0.174, sy=0.174),
    ):
        if cast:
            cast[1](t)
        else:
            sami(t, look=(0.68, -0.58), tilt=-15, light=light)
    holdall(968, 602, 0.58)
    holdall(1322, 603, 0.41)
    glow(1086, 332, 148, "ffbd5c", 0.2)


def street(t, bus=False, poster=False, cast=None):
    setpiece(roads)
    rain(t, 710, 0.62, 0.36, 50, 588)
    setpiece(shelter)
    family(t, cast=cast)
    with clip((732, 181, 855, 45)):
        ripples(t, 87, 180, 193, 33)
    # Roof run-off accumulates and falls in discrete streams.
    for i in range(11):
        x = 721 + ((i * 1553) % 860)
        y = 269 + ((t * 2.2 + i * 0.53) % 1) ** 2 * 337
        line(x, 268, x - 0.6, 274 + i % 7, "ffffce", 1.4, 0.7)
        line(x - (y - 269) * 0.018, y, x - (y - 269) * 0.018 + 0.4, y - 9, "c9ddd2", 1.8, 0.53)
    if bus:
        arrival(t)
    else:
        x = -569 + ((t + 6.56) * 398) % 2750
        if not poster:
            glow(x, 551, 369, "6fbcce", 0.28, 148)
            glow(x, 728, 318, "9acbd3", 0.36, 55)
    ripples(t, 179, 635, 810)
    rain(t, 661, 1.12, 0.46, 17)
    rain(t, 62, 1.79, 0.29, 694)
    glow(1104, 272, 416, "ff963d", 0.15)


def bus_body():
    # Relative to front bumper (0,0 here is on top of the destination board).
    shape(
        "M-1394 27L-232-3L-74-2Q-22 1-17 65L8 357V495Q7 526-34 526L-1272 551L-1408 499Z",
        lg(0, 57, 0, 540, "e69c53", "ab5040", "4c2334", "182639", "256175"),
        "0c1422",
        5,
    )
    fill(
        "M-1314 52L-199 1Q-146 2-163 168L-163 535L-1339 562Z",
        lg(-1290, 20, -167, 480, "14263c", "142438", "0b1729", "1c4856"),
    )
    fill(
        "M-1268 412L-154 392V516L-1268 531Z",
        lg(-170, 379, -166, 556, "426878", "377078", "164054", "0a2135"),
    )
    fill("M-1300 25L-232-2L-162 2L-176 41L-1329 74Z", "458186")
    stroke("M-1284 32L-223 6L-125 6Q-43 1-29 38", "9cc0b7", 5, 0.88)
    stroke("M-1282 345L-173 328M-1282 352L-173 335", "f2bb62", 3)
    stroke("M-1266 492L-172 478", "b3c395", 3, 0.66)
    for i in range(6):
        x = -1227 + i * 134
        y = 122 - i * 4
        rect(x, y, 121, 207, lg(x, y, x + 58, y + 164, "c18351", "f1bb68", "845646", "363044"), r=11)
        with clip((x, y, 121, 207)):
            rect(x, y + 22, 121, 7, "ffe093")
            glow(x + 72, y + 18, 188, "ffb73f", 0.69)
            rect(x + 86, y + 20, 4, 188, "483138")
            for j in range(2):
                oval(x + 26 + j * 64, y + 186, 42, 38, "152434")
                rect(x + j * 72 - 4, y + 125, 59, 96, "1c2a38", r=20)
            if i in [1, 2, 5]:
                fill(
                    poly([(x + 52, y + 127), (x + 60, y + 91), (x + 82, y + 91), (x + 91, y + 135)]),
                    "27313a",
                )
                oval(x + 73, y + 83, 27, 36, "243141")
                oval(x + 84, y + 86, 15, 21, "273341")
                oval(x + 77, y + 155, 51, 39, "1a2836")
            fill(poly([(x + 72, y), (x + 99, y), (x + 28, y + 207), (x - 4, y + 207)]), "ffd58c", 0.16)
        outline(x, y, 121, 207, "071425", 4, r=11)
        line(x, y + 55, x + 121, y + 55, "223042", 5)
    rect(-409, 32, 225, 483, "0b1c2e", r=15)
    # Destination board and the driver's cab.
    shape(
        "M-161 38Q-148 11-87 13Q-32 12-27 60L5 339L-153 371Z",
        lg(-105, 56, -71, 369, "0d1829", "27445a", "2a4352", "0a1d32"),
        "0d1b2b",
        7,
    )
    fill("M-137 87L-95 83L-139 307Z", "7ca1aa", 0.28)
    shape("M-409 34L-93 21Q-41 21-38 64L-35 101L-408 117Z", "0c1422", "0a1727", 6)
    with group(-225, 79, 1, -2.5):
        text("12  HARBOR", 0, 11, 54, "ff9430", "narrow", 650, "center", 2, 0.63, 8)
        text("12  HARBOR", 0, 11, 54, "ffc858", "narrow", 650, "center", 2)
        for j in range(-36, 14, 4):
            line(-142, j, 142, j, "0c111e", 1.3, 0.49)
    # Mirror arm, visor, driver in silhouette and wipers.
    stroke("M-93 102Q-22 91 18 143L27 195", "0c1725", 9)
    rect(9, 151, 35, 80, "0d2030", r=9)
    rect(35, 158, 4, 63, "a3cac5", r=2)
    fill(
        "M-148 346V257Q-146 218-120 210Q-146 201-141 174Q-141 145-111 142Q-72 140-76 184L-68 194L-83 196L-84 219L-39 277L-14 284V345Z",
        "091626",
    )
    stroke("M-23 323L-97 287M-17 283L-64 327", "112034", 10)
    stroke("M-148 322L-36 269M-36 289L-36 183M-144 364L-8 338", "0a1928", 5)
    line(-132, 345, -76, 155, "6b9ba4", 4, 0.49)
    fill("M-10 351L4 350V485L-146 518L-147 382Z", lg(-114, 364, -70, 516, "336172", "33536a", "133145"))
    stroke("M-135 390L0 365M-135 395L-1 371", "ffc25d", 3)
    for y in range(415, 454, 10):
        line(-81, y, -34, y - 9, "102b41", 4)
    fill("M-159 487L6 458L11 492L-154 529Z", "0b1828")
    rect(-151, 463, 49, 11, "eef9e4", r=4)
    rect(-29, 441, 32, 10, "fff7bf", r=4)
    rect(-133, 423, 37, 8, "ffa544", r=3)
    rect(-87, 470, 54, 15, "c69147", r=2)
    for x in [-1298, -1048, -775, -478, -397, -198]:
        rect(x, 449, 28, 9, "f89f35", r=3)
        glow(x + 4, 449, 21, "ff8e2f", 0.68)
    for x in [-1114, -534]:
        oval(x, 505, 108, 110, "0b1726")
        ring(x, 505, 104, 110, "547882", 5, 0.75)
    text("NP — 17", -920, 428, 22, "99ada1", "narrow", 500, "center", 3)


def wheel(x, y, rot):
    with group(x, y, 1, rot):
        oval(0, 0, 87, 87, "07111e")
        for r, col, w in [
            (81, "172535", 4),
            (75, "112030", 3),
            (51, "395363", 4),
            (39, "556673", 5),
            (31, "161d2c", 5),
        ]:
            ring(0, 0, r, r, col, w)
        oval(0, 0, 31, 31, lg(-16, -18, 14, 23, "395568", "152331"))
        oval(0, 0, 17, 17, "1a2531")
        for n in range(8):
            a = n * pi / 4
            oval(32 * cos(a), 32 * sin(a), 4, 4, "8da19a")
            oval(44 * cos(a), 44 * sin(a), 6, 6, "071423")
    glow(x + 42, y - 48, 69, "fd965d", 0.25)


def doors(t):
    slide = smooth(t, 64.14, 65.25)
    with clip((-389, 129, 203, 387)):
        rect(-399, 128, 215, 391, lg(0, 130, 0, 519, "ffc779", "9d4c2c", "4f3528", "ce8147"))
        rect(-375, 144, 175, 9, "fff2aa", r=4)
        glow(-300, 154, 174, "ffbf50", 0.79)
        for x in [-358, -226]:
            line(x, 170, x, 418, "703f2c", 9)
            line(x + 3, 169, x + 3, 410, "ffd079", 4)
        for y in [389, 424, 458, 495]:
            rect(-400, y, 231, 29, "293140")
            rect(-389, y, 205, 6, "ffcc79")
            rect(-392, y + 7, 220, 4, "835040")
        for i in [0, 1]:
            x = -392 + 103 * i + 76 * slide * (2 * i - 1)
            rect(x, 125, 103, 397, "112034", r=7)
            rect(x + 13, 138, 78, 344, lg(0, 137, 0, 485, "c08046", "92533e", "293843", "162833"), r=8)
            line(x + 29, 157, x + 29, 426, "ca8750", 5, 0.79)
            line(x + 7, 134, x + 7, 514, "b18a59", 2.2)
            line(x + 23, 152, x + 82, 152, "ffc078", 4)
            fill(poly([(x + 19, 414), (x + 91, 172), (x + 91, 224), (x + 19, 455)]), "80cccc", 0.17)
    glow(-292, 395, 222, "ff9833", slide * 0.64, 273)


def arrival(t):
    # Constant deceleration, a small rebound as the suspension settles.
    q = ramp(t, 61.13, 64.08)
    x = 889 - 1115 * (1 - q) ** 2
    bounce = 4.7 * bell(t, 64.05, 0.15) - 2.2 * bell(t, 64.29, 0.13)
    y = 111 + 1.1 * sin(t * 11) * (0.07 + 1 - q) + bounce
    oval(x - 590, 686, 730, 34, "07121f", 0.82, 13)
    with group(x, y):
        glow(-112, 466, 555, "fabc69", 0.68, 133)
        fill("M-99 447L321 503L589 603L-62 491Z", lg(-78, 463, 569, 574, "fff4ba99", "fef1a700"))
        with group(-1600, -8):
            # Static coach, moving carriage.
            setpiece(busplate)
        for d in [-1114, -534]:
            wheel(d, 498 - bounce, x * 0.653)
        doors(t)
        for j, k in [(-121, 464), (-19, 445)]:
            star(j, k, 134, "ffdc86", 0.87)
            glow(j, k, 420, "ffbc69", 0.28)
            glow(j + 20, 615, 86, "ffc75e", 0.59, 110)
            glow(j + 102, 563, 572, "ffc151", 0.3, 52)
        glow(-293, 583, 145, "ff9739", 0.26 + 0.5 * smooth(t, 64, 65.2), 96)
        if sin(t * 7) > 0.0:
            glow(-120, 424, 66, "ff8233", 0.59)
        with group(-1410, 100), clip((182, 7, 1240, 218)):
            window_water(t, 281, 982, 0.65)
        for xx in [-530, -1111]:
            with group(xx, 583):
                if q < 0.95:
                    rng = Random(335)
                    for i in range(34):
                        p = (t * 2.38 + rng.random()) % 1
                        dx = p * rng.uniform(140, 295)
                        h = 4 * p * (1 - p) * rng.random() * 100
                        oval(-51 - dx, -h, 53, 12, "aec7c7", (1 - q) * (1 - p) * 0.22, 7)
    glow(x - 29, y + 444, 490, "ffb755", 0.38, 119)
    for i in range(95):
        r = Random(i)
        px = x + r.uniform(-370, 100) + 4 * cos(t * 3.5 + i)
        py = r.uniform(690, 801)
        line(px, py, px + r.uniform(3, 61), py, "ffcc75", r.uniform(0.4, 3.7), r.uniform(0.1, 0.48))


def busplate():
    with group(1600, 8):
        bus_body()


def arriving(t):
    street(t, True)
