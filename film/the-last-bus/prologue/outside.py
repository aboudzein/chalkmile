"""The landing. The shot axis stays on the outside of the school ramp."""

from itertools import pairwise
from math import cos, pi, sin
from random import Random

import ink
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
    outline,
    oval,
    pulse,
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
from .home import chair_back, chair_front
from .keepsakes import legs, resting_hand, rose, star
from .light import breath, dust, flare, pool, snow, winter_light
from .script import lips


def door_leaf(t=0, move=0, spring=False):
    # Local door is 1000 x 2040. The lock, small sign and its reflection
    # recur in another season and later on the on-call desk.
    wobble = 7 * move
    rect(-4, -21, 1008, 2063, lg(96, 206, 881, 1371, "34556a", "1e4552", "285062", "142d49"))
    rect(29, 14, 919, 2022, lg(230, 236, 684, 1514, "355869", "386269", "25475c", "26394e"))
    outline(40, 29, 888, 1977, "0a2035", 7)
    outline(47, 37, 877, 1962, "75a2a9", 4, 0.63)
    rect(91, 49, 757, 946, "0a2233", r=7)
    rect(110, 64, 713, 909, lg(91, 100, 905, 957, "164349", "47353b", "815449", "353443"))
    with clip((114, 65, 705, 904)):
        rect(125, 85, 679, 883, lg(256, 119, 831, 957, "153043", "73493b", "b27145", "33233b"))
        glow(312, 157, 387, "ffb559", 0.7)
        for i in range(8):
            x = 113 + i * 104
            rect(x, 580, 13, 472, "2e2737", 0.55, blur=8)
            oval(x, 247 + sin(i * 3) * 141, 19, 24, "ffc678", 0.64, 8)
            glow(x, 247 + sin(i * 3) * 141, 68, "ffc573", 0.35)
        rect(244, 705, 136, 148, "f8ba62", 0.37, blur=11)
        for j in range(32):
            x = -915 + 81 * j
            line(x, 64, x + 805, 970, "322b37", 2, 0.54)
            line(x, 64, x - 811, 970, "423843", 2, 0.63)
        fill("M124 585L521 98H753L232 964H109Z", "82daf3", 0.11)
        fill("M773 498L422 976H701L859 846Z", "ffecb7", 0.19)
    stroke("M113 75V965H817", "b2ccbf", 6, 0.78)
    rect(89, 994, 763, 38, lg(0, 990, 0, 1031, "b8c4b5", "778e92", "183140", "0b1b2c"), r=4)
    if not spring:
        fill(
            "M72 983Q153 947 254 961Q281 942 386 973Q442 957 528 989L551 1006L66 1005Z",
            lg(310, 946, 300, 1014, "f8f5de", "76b3c9"),
        )
    with group(457, 677, 1, -1.8):
        rect(-267, -182, 558, 340, "0e2131", 0.69, 4, 13)
        rect(
            -277, -188, 560, 336, lg(-228, -189, 308, 177, "fff8d6", "e3d2a9", "e8dea7", "b2b296"), r=7
        )
        outline(-261, -171, 526, 294, "264350", 4, 0.91, 4)
        star(7, -141, 19)
        text("GYM", 4, -27, 110, "1c3d4a", "sans", 800, "center", 12)
        line(-212, -4, 216, -4, "9e704f", 4)
        text("Locks at 6 PM", 0, 77, 68, "953830", "narrow", 700, "center")
        for x in (-239, 226):
            with group(x, -167, 1, -31 if x < 0 else 44):
                rect(-71, -28, 142, 54, "fff4c7", 0.44)
    # Dull brass and an enamel latch. A small give and recoil.
    rect(724, 1038, 224, 400, "0c2032", 0.69, 24, 12)
    rect(
        721,
        1037,
        186,
        360,
        lg(730, 1041, 879, 1401, "a5b4ad", "3e6374", "778c91", "34516a", "688794"),
        r=14,
    )
    outline(725, 1040, 176, 351, "cbdfd3", 4, 0.71, 13)
    outline(720, 1035, 193, 371, "071c35", 4, 0.91, 18)
    for x, y in [(744, 1064), (868, 1064), (744, 1369), (868, 1369)]:
        oval(x, y, 10, 10, "1c3345")
        line(x - 5, y + 4, x + 6, y - 4, "9da78d", 3)
    oval(805, 1123, 55, 55, "193348")
    oval(804, 1120, 51, 51, lg(781, 1080, 843, 1161, "caa25b", "fff0b4", "9d6448", "613c39"))
    ring(805, 1121, 38, 38, "644036", 4)
    line(805, 1109, 804, 1139, "1e2231", 12)
    oval(805, 1108, 10, 10, "222032")
    oval(805, 1262, 71, 72, lg(782, 1199, 805, 1328, "cfd1b7", "877f70", "233749"))
    oval(805, 1265, 59, 57, "132c3e")
    with group(805, 1260, 1, -wobble):
        line(-322, 34, -12, 36, "0f2235", 73, 0.69, 11)
        rect(
            -362,
            -41,
            402,
            82,
            lg(0, -41, 0, 41, "101d33", "86a5ab", "c6c5ac", "405569", "0b243d", "203044"),
            r=32,
        )
        line(-329, -25, -11, -25, "bce3d4", 5)
        line(-311, -16, -107, -16, "ffe9be", 4, 0.84)
        oval(5, -2, 46, 46, lg(-21, -44, 28, 45, "486b78", "c4c9b5", "253b4d", "1f2638"))
        stroke("M-358-11Q-352-40-316-41H-73", "d0eeea", 6, 0.83)
        if not spring:
            fill("M-370-29Q-371-58-297-54Q-253-69-174-50L-109-37L-364-31Z", "d5ece6", 0.93)
    rect(929, -15, 28, 2070, "142e43")
    line(946, -13, 946, 2062, "569397", 4, 0.64)
    line(991, -12, 991, 2062, "060f20", 22)
    line(969, -12, 969, 2062, "75babe", 3, 0.62)
    if spring:
        rect(-3, -29, 994, 2121, "ffbe58", 0.18)


def school():
    r = Random(3296)
    rect(0, 0, 1600, 800, lg(151, 18, 334, 712, "09182d", "133450", "4a7384", "1c2d46"))
    glow(614, 368, 567, "86d8ff", 0.21)
    for i in range(14):
        x = i * 81 - 45
        y = r.randint(61, 334)
        rect(x, y, 114, 544, lg(x, y, x + 111, y + 184, "2f485e", "1e3a56", "17314a"))
        for j in range(14):
            for k in range(4):
                shade = r.choice(["efac64", "ffc677", "87c3d5", "cdf4fb", "113251", "15324a"])
                rect(x + 10 + k * 21, y + 17 + j * 32, 10, 19, shade, 0.42)
    with layer(blur=2):
        for j in range(14):
            x = r.uniform(-32, 875)
            y = r.uniform(340, 515)
            line(x, y, x, 609, "15293f", 5)
            s = r.uniform(0.45, 1)
            for a in range(4):
                with group(x, y + 37 * a, s + 0.13 * a):
                    fill(
                        "M0-201L-77-78L-48-87L-87-34L-67-39L-108 14Q-22 42 89 24L58-16L81-4L38-98L57-77Z",
                        "11293e",
                    )
                    stroke("M-74-76L-35-99L-85-36M-60 4L-25-10L36 0", "5587a0", 7)
    # Brick wall at the corner of the gym.
    rect(818, -64, 812, 755, lg(820, 45, 1414, 539, "261e35", "484047", "342939", "17253c"))
    for j in range(24):
        for k in range(8):
            x = 738 + k * 122 + 61 * (j % 2)
            if x < 818:
                continue
            y = -12 + 31 * j
            rect(x, y, 118, 27, r.choice(["20465e", "3f4961", "844435", "ac6141", "1e344f"]), 0.32, 3)
            line(x + 5, y + 2, x + 110, y + 2, "b3b5a3", 1, 0.24)
    for x in [846, 894, 1525, 1576]:
        rect(x, -14, 38, 697, lg(x, 0, x + 38, 0, "101936", "506677", "283948", "0c1e33"))
    rect(963, -19, 539, 683, "0a192e")
    rect(984, -12, 495, 653, "4f7180")
    rect(995, -13, 475, 633, "0b1a2e")
    with group(1082, 10, 0.31):
        door_leaf()
    for x in (1004, 1398):
        rect(x, -16, 60, 657, lg(x, -35, x + 60, 651, "3d4954", "68423e", "78534d", "142f41"))
        for k in range(4):
            rect(x - 4, 137 * k, 72, 11, "14283a")
        line(x + 4, 0, x + 4, 651, "75969e", 5)
    rect(813, 615, 787, 82, "212638")
    rect(0, 630, 1600, 170, lg(228, 619, 253, 827, "344e6c", "83acb5", "557693", "314a70"))
    fill(
        "M0 603Q136 582 210 607Q456 589 543 614Q677 578 753 613L819 630Q971 590 1131 652Q1403 604 1610 641V695L-49 688Z",
        lg(605, 601, 613, 685, "d4eae2", "8fbcca", "66849f"),
    )
    for j in range(138):
        x = r.uniform(0, 1600)
        y = r.uniform(603, 802)
        oval(x, y, r.uniform(4, 28), r.uniform(0.7, 3.1), "1c3c60" if j % 3 else "c9e4dc", 0.45)
    for d in [0, 49]:
        stroke(f"M0 {725 + d}Q372 {689 + d} 664 {709 + d}T1050 {718 + d}", "334e68", 6, 0.7)
        stroke(f"M0 {721 + d}Q372 {684 + d} 664 {705 + d}T1050 {714 + d}", "bad1d3", 2.3, 0.72)
    # Ramp rail and street light. Warm light on the landing, cold beyond it.
    for x in range(41, 953, 231):
        line(x, 362, x, 663, "132333", 18)
        line(x - 5, 373, x - 5, 660, "98c7d4", 4, 0.51)
        oval(x, 659, 18, 6, "324560")
    for y in [377, 477]:
        line(-56, y, 761, y, "12273b", 17)
        line(-50, y - 5, 772, y - 5, "8eb3bf", 5)
        stroke(f"M-31 {y - 8}Q67 {y - 19} 149 {y - 8}Q267 {y - 17} 492 {y - 11}H762", "cde3e4", 8, 0.82)
    with group(221, 103):
        rect(-11, 3, 22, 537, lg(-11, 60, 11, 60, "102037", "526873", "13273e"), r=7)
        fill("M-30 56L-59-59H59L30 56Z", "ffcb78")
        stroke("M-19 55L-28-49H10L18 55", "ffefa6", 9)
        fill("M-77-50L-14-91L0-118L13-89L77-50Z", "253644")
        stroke("M-59-48L-33 52H35L59-48Z", "233344", 8)
        stroke("M-79-52L-15-91L27-83", "a0c4ce", 7)
        flare(0, 0, 401, 0.84)
    pool(1376, 19, 379, 0.75)
    fill("M1241 0H1446L1696 707H894Z", lg(1443, 25, 1303, 659, "ffb4552f", "ffc35a08"))


def world(t, cx, cy, s, blur=2.6):
    rect(0, 0, 1600, 800, "172943")
    with layer(blur=blur), camera(cx, cy, s):
        setpiece(school)
    snow(t, amount=0.94)


def reach(t, move):
    with group(805, 1260, 1, -7 * move):
        # Foreshortened right hand, fingers curling over the lever. The
        # edge of the sleeve slides forward a little after the wrist.
        enter = smooth(t, 49.21, 49.68)
        out = smooth(t, 50.36, 51.46)
        curl = enter * (1 - out)
        with group(
            -221 - 36 * (1 - enter) - 99 * out, 8 + 152 * (1 - enter) + 339 * out, 1.02, -18 + 14 * curl
        ):
            oval(0, 46, 139, 69, "111927", 0.6, 13)
            fill("M-46 43Q46 89 92 22Q119 46 85 66L23 142L-36 127Z", "8e3e35")
            for j in range(4):
                a = 12 * (j - 1)
                with group(-75 + j * 44, 4 + 7 * abs(j - 1), 1, a):
                    l = 115 + 9 * sin(j * 1.6) - 27 * curl
                    d = f"M-28 39Q-42 -20 -33 {-l + 31}Q-30 {-l} -5 {-l}Q15 {-l + 2} 24 {-l + 20}L24 46Z"
                    shape(d, lg(-39, -46, 23, 2, "9c4c47", "fcc384", "ca7655"), "612b3a", 3.2)
                    stroke(f"M-28 {-l + 31} Q-20 {-l + 1} 5 {-l + 10}", "ffeba4", 5, 0.73)
                    stroke("M-17-27Q2-31 19-21", "995044", 2.7)
                    stroke("M-8-21Q12-25 17-20", "995044", 2)
            shape(
                "M74 7Q85 72 70 108L18 176L-104 154L-99 32L-87-46Q-52-57-44-23L-19 6L-10-24Q15-33 35-7Z",
                lg(-75, -19, 42, 95, "d77856", "f7b776", "e79466", "ae5a52"),
                "652a3d",
                3.1,
            )
            fill("M-84-18H66L73 16L-94 49Z", lg(-3, -19, 16, 49, "e69464", "f9b67c"))
            stroke("M-82 4Q-56-10-43 8M-32-4Q-14-13-1 0M5-3Q19-8 39 7M44 10L64 10", "aa5144", 3)
            stroke("M-82 14L-56 10M-24 4L-6 5M14 5L29 9", "ffdf91", 4.7, 0.92)
            fill("M73 29Q76 100 14 151L-20 139L-37 114Z", "824044", 0.37)
            with group(-54, 128, 1, 26 - 9 * curl):
                rect(-101, -24, 185, 131, "e5c391", r=8)
                shape(
                    "M-129-2L116 13L93 265L129 418L101 883L-243 839Z",
                    lg(-174, 91, 131, 86, "27374f", "405777", "13253c", "091724"),
                    "101632",
                    6,
                )
                stroke("M-93 14L95 24M-65 247L65 186M-73 264L-3 245", "7592a7", 5, 0.81)
                for j in range(3):
                    oval(66, 69 + 36 * j, 15, 15, "0c1524")
                    stroke(f"M53 {62 + 36 * j} Q69 {47 + 36 * j} 76 {60 + 36 * j}", "a8896e", 4)
            glow(-42, -21, 144, "ffb669", 0.21)


def threshold(t):
    spring = t > 70
    u = ramp(t, *((74.89, 76.44) if spring else (49.27, 51.89)))
    move = (
        pulse(t, 74.9, 75.07, 75.17, 75.59) if spring else bell(t, 49.64, 0.066) + bell(t, 49.94, 0.079)
    )
    swing = smooth(t, 75.22, 76.27) if spring else 0
    cx = 587 + 103 * swing if spring else 607 - 143 * u
    cy = 954 - 41 * swing if spring else 1170 - 417 * smooth(t, 49.77, 51.43)
    zoom = (0.87 + 0.37 * swing) if spring else 0.893 + 0.117 * u
    rect(0, 0, 1600, 800, "1a2237")
    with camera(
        cx + 4 * sin(t * 41) * move,
        cy + 3 * cos(t * 42) * move,
        zoom,
        -3.6 + 3 * u if not spring else -0.9 * move,
    ):
        rect(-800, -104, 3315, 2412, lg(48, 5, 2382, 491, "091427", "154458", "1a2637", "211023"))
        for sign, xx in ((1, -450), (-1, 1437)):
            with group(xx, 0, sign, sy=1):
                rect(-50, -101, 379, 2136, "0d2536")
                rect(
                    -11, -60, 311, 2139, lg(18, 115, 413, 1587, "c67446", "743938", "253543", "0f2f45")
                )
                for j in range(7):
                    rect(-42, 68 + j * 306, 389, 41, "1d2c42")
                line(-3, 0, -3, 1908, "97cace", 8, 0.61)
                rect(334, -26, 72, 2074, lg(334, 0, 406, 0, "0c2034", "509294", "162e44"))
                line(432, -5, 432, 2089, "061c31", 22)
        if spring:
            with clip((0, 0, 994, 2086)):
                rect(0, 0, 1001, 2086, lg(595, 378, 413, 1382, "effde4", "ffdea0", "f29f5b", "8b483d"))
                with layer(blur=5):
                    for x in (177, 649, 914):
                        rect(x - 100, 142, 220, 1940, "4e383a", 0.52)
                        for j in range(6):
                            rect(x - 79, 260 + j * 244, 173, 210, "fff0bd", 0.84)
                    for x in (162, 372, 585, 842):
                        line(x, 0, x, 458 + x * 0.21, "854342", 4)
                        with group(x, 458 + x * 0.21, 0.91):
                            for j in range(6):
                                with group(0, 0, 1, 60 * j):
                                    oval(0, -49, 28, 43, "f29f50" if x in (162, 585) else "dc6554")
                            oval(0, 0, 26, 26, "ffd979")
                for x in (87, 702, 996):
                    with layer(blur=20):
                        oval(x, 912 + 113 * sin(x), 98, 133, "663236", 0.64)
                        oval(x, 1485 + 113 * sin(x), 186, 463, "653f3e", 0.64)
                glow(677, 802, 789, "fff4ba", 0.82)
                dust(t, 98)
        else:
            rect(-8, 0, 1013, 1905, "0b192d")
        if swing < 0.997:
            with group(0, 0, max(0.007, cos(swing * pi / 2)), sy=1):
                # Off-axis view into the corridor as the door pivots inward.
                ink.c.skew(0, swing * 0.11)
                door_leaf(t, move, spring)
                if spring:
                    with group(480, 714, 1, 2):
                        rect(-360, -257, 709, 432, "fff1c6", r=4)
                        outline(-344, -239, 676, 395, "578172", 6, 1, 4)
                        text("Spring Concert", 0, -93, 80, "233b53", "book", 700, "center")
                        text("Open until 9 PM", 0, 25, 73, "22624b", "narrow", 800, "center")
                        star(0, 98, 41)
                        for x, a in [(-312, -43), (302, 48)]:
                            with group(x, -211, 1, a):
                                rect(-80, -30, 170, 58, "ffe9b4", 0.64)
                if not spring:
                    reach(t, move)
                rect(957, -1, 61, 2031, "233941")
                line(987, 33, 986, 2036, "486574", 5)
                if spring:
                    line(1012, 0, 1012, 2000, "fff1aa", 17, 0.88)
        if spring:
            flare(1023 - 296 * swing, 787, 827, 0.42 + 1.24 * swing)
            rect(-667, 0, 2856, 2107, "fff2d3", 0.24 * swing)
        else:
            glow(366, 590, 397, "ffbc62", 0.29)
    if not spring:
        winter_light(t)
        snow(t, False, 0.65, 0.69)
        snow(t, True, 0.65, 0.76)
    else:
        dust(t, 97)
        rect(0, 0, 1600, 800, "fff2c7", 0.19 * swing)


# The actors exchange glances, then break eye contact for the confession.
def child(t):
    dx = anim(
        t,
        (42, 0.43),
        (43.91, 0.84),
        (45.07, 0.91),
        (46.65, 0.85),
        (47.04, 0.58),
        (47.56, 0.88),
        (48.87, 0.97),
        (50, 0.75),
        (51.7, 0.98),
        (52.05, 0.9),
        (52.56, 0.58),
        (53.21, 0.79),
        (53.92, 0.77),
        (54.17, -0.32),
        (54.36, -0.21),
        (54.89, -0.42),
        (55.42, -0.07),
        (56.82, 0.12),
        (57.55, 0.37),
        (57.77, 0.69),
        (58.51, 0.83),
        (59.15, 0.74),
        (60.57, 0.98),
        (61.51, 0.91),
        (63.86, 0.73),
        (64.64, 0.19),
        (65.08, 0.72),
        (65.69, 0.96),
        (66.27, 0.65),
        (67.1, 0.07),
        (67.71, 0.68),
        (68.3, 0.71),
        (69.61, 0.12),
    )
    dy = anim(
        t,
        (42.4, 0.49),
        (43.92, 0.18),
        (45.4, 0.22),
        (46.78, 0.19),
        (47.49, 0.29),
        (49.49, -0.08),
        (50.31, -0.49),
        (51.93, -0.3),
        (52.52, 0.18),
        (53.54, 0.11),
        (53.96, 0.23),
        (54.21, 0.75),
        (55.17, 0.91),
        (55.65, 0.69),
        (56.47, 0.95),
        (57.36, 0.73),
        (57.78, 0.43),
        (58.27, 0.16),
        (59.81, 0.14),
        (60.56, -0.18),
        (61.62, 0.1),
        (64.21, 0.22),
        (64.54, 0.71),
        (65.11, 0.28),
        (65.58, 0.15),
        (66.47, 0.32),
        (67.59, 0.62),
        (68.64, 0.08),
        (69.02, 0.72),
    )
    lids = blink(
        t,
        43.56,
        45.26,
        46.87,
        48.42,
        51.95,
        53.47,
        54.13,
        55.76,
        56.99,
        57.50,
        59.08,
        60.29,
        61.46,
        63.12,
        64.23,
        65.25,
        66.58,
        67.32,
        68.82,
    )
    lids *= (
        1
        - 0.67 * pulse(t, 54.14, 54.38, 54.53, 54.89)
        - 0.67 * pulse(t, 56.71, 56.97, 57.2, 57.41)
        - 0.91 * smooth(t, 68.33, 68.89)
    )
    tilt = anim(
        t,
        (42, -1),
        (44.38, -3),
        (45.64, 1),
        (46.36, -4),
        (47.25, 4),
        (49.36, -1),
        (51.67, -8),
        (52.24, -6),
        (52.9, 1),
        (53.26, -4),
        (53.88, -3),
        (54.28, 4),
        (54.8, 8),
        (55.41, 7),
        (56.63, 14),
        (57.22, 16),
        (58.16, 6),
        (59.5, 3),
        (60.29, 5),
        (60.93, -9),
        (61.41, -6),
        (62.5, -3),
        (64.53, 5),
        (65.13, -3),
        (65.77, -8),
        (66.48, 0),
        (67.59, 4),
        (68.15, -4),
        (69.4, 9),
    )
    turn = anim(
        t,
        (42, 0.12),
        (43.8, 0.38),
        (45.73, 0.41),
        (46.86, 0.18),
        (47.42, 0.27),
        (49.47, 0.56),
        (51.44, 0.53),
        (52.56, 0.14),
        (53.77, 0.34),
        (54.52, -0.31),
        (55.03, -0.38),
        (56.3, -0.18),
        (57.26, -0.32),
        (58.47, 0.19),
        (60.54, 0.33),
        (61.2, 0.41),
        (64.45, 0.16),
        (65.6, 0.37),
        (67.64, 0.22),
        (69.12, 0.11),
    )
    smile = anim(
        t,
        (42, -0.22),
        (46.07, -0.46),
        (47.2, -0.44),
        (51.02, -0.2),
        (52, -0.29),
        (53.55, -0.19),
        (54.12, -0.33),
        (55.03, -0.18),
        (55.8, -0.28),
        (56.67, -0.58),
        (57.94, -0.34),
        (60.39, -0.17),
        (61.51, 0.07),
        (62.54, -0.04),
        (63.74, 0.21),
        (64.55, 0.32),
        (65.41, 0.68),
        (66.34, 0.44),
        (66.89, 0.67),
        (67.84, 0.44),
        (68.96, 0.52),
    )
    brow = anim(
        t,
        (42, 0.42),
        (43.91, 0.88),
        (45.42, 1.04),
        (47.26, 1.23),
        (51.73, 0.88),
        (52.79, 0.57),
        (54.3, 1.17),
        (55.2, 1.31),
        (57.45, 1.21),
        (58.62, 0.92),
        (60.25, 0.83),
        (60.92, 1.15),
        (62.63, 0.71),
        (64.56, 0.83),
        (65.13, 0.47),
        (66.2, 0.53),
        (69.6, 0.17),
    )
    wet = anim(
        t,
        (41.9, 0.07),
        (46, 0.25),
        (51.7, 0.46),
        (54.41, 0.54),
        (56, 0.69),
        (56.32, 0.77),
        (57.02, 0.95),
        (57.67, 1),
        (59.35, 1),
        (62.17, 0.995),
        (64.49, 0.99),
        (65.34, 0.984),
        (69, 0.99),
    )
    return Acting(
        dx,
        dy,
        lids,
        tilt,
        turn,
        smile,
        brow,
        5 * bell(t, 46.21, 0.33)
        - 6 * bell(t, 53, 0.25)
        + 7 * bell(t, 56.49, 0.33)
        + 6 * bell(t, 57.23, 0.21)
        + 5 * bell(t, 61, 0.24)
        + 4 * sin(t * 9) * bell(t, 65.1, 0.53),
        wet,
        15
        + 12 * sin(t * 1.69)
        + 17 * bell(t, 46.3, 0.93)
        - 22 * bell(t, 54.97, 1.03)
        + 37 * smooth(t, 68, 69),
    )


def father(t):
    dx = anim(
        t,
        (42, 0.09),
        (43.6, 0.25),
        (43.99, 0.79),
        (44.8, 0.93),
        (46.66, 0.8),
        (47.86, 0.89),
        (48.67, 0.58),
        (49.23, 0.93),
        (49.74, -0.43),
        (51.4, 0.56),
        (53.77, 0.71),
        (56.6, 0.82),
        (57.69, 0.75),
        (58.73, 0.31),
        (59.15, 0.86),
        (59.82, 0.89),
        (62.2, 0.88),
        (63.31, 0.69),
        (63.96, 0.91),
        (65.34, 0.77),
        (66.8, 0.29),
        (67.36, 0.68),
        (68.19, 0.92),
        (69.62, 0.81),
    )
    dy = anim(
        t,
        (41.87, 0.42),
        (43.69, 0.81),
        (44.21, -0.11),
        (45.44, -0.26),
        (48.49, -0.18),
        (49.35, -0.03),
        (50.36, -0.35),
        (51.7, -0.25),
        (54.01, -0.18),
        (56.97, 0.36),
        (57.73, -0.06),
        (58.7, 0.21),
        (59.44, -0.14),
        (62.51, -0.22),
        (64.13, -0.34),
        (66.26, 0.03),
        (66.92, 0.42),
        (68.18, -0.1),
        (69.55, 0.46),
    )
    tilt = anim(
        t,
        (41, 4),
        (43.54, 7),
        (44.52, -5),
        (45.68, -3),
        (47.78, -4),
        (48.41, 1),
        (48.88, -2),
        (49.52, -5),
        (51.73, -4),
        (56.87, 4),
        (57.48, -4),
        (58.17, -1),
        (58.89, 5),
        (59.48, -4),
        (59.98, -5),
        (62.18, -2),
        (63.32, -4),
        (63.91, -7),
        (64.38, -4),
        (65.83, -3),
        (66.56, 2),
        (67.03, -9),
        (67.41, -2),
        (68.23, -5),
        (69.52, 8),
    )
    smile = anim(
        t,
        (41, 0.37),
        (43.61, 0.22),
        (44.67, 0.42),
        (45.91, 0.23),
        (47.67, -0.04),
        (48.82, 0.23),
        (49.66, -0.15),
        (53.77, -0.21),
        (56.4, -0.08),
        (57.61, 0.17),
        (58.98, 0.39),
        (59.76, 0.24),
        (60.61, 0.43),
        (62.11, 0.28),
        (62.86, 0.24),
        (64.06, 0.86),
        (65.9, 0.53),
        (66.72, 1.12),
        (67.46, 0.8),
        (68.64, 0.55),
        (69.82, 0.76),
    )
    brow = (
        0.31
        + 0.39 * bell(t, 48.51, 1.07)
        + 0.51 * bell(t, 57.64, 0.63)
        + 0.36 * bell(t, 59.53, 0.61)
        + 0.26 * bell(t, 63.4, 0.34)
    )
    return Acting(
        dx,
        dy,
        blink(
            t,
            43.77,
            45.42,
            47.66,
            48.91,
            49.48,
            52.6,
            56.52,
            57.8,
            58.76,
            59.88,
            62.6,
            63.71,
            65.45,
            66.85,
            67.25,
            68.92,
        )
        * (1 - smooth(t, 68.46, 69.14)),
        tilt,
        0.3 * dx,
        smile,
        brow,
        4 * bell(t, 48.2, 0.23)
        + 6 * bell(t, 57.45, 0.23)
        + 7 * bell(t, 59.15, 0.18)
        + 6 * sin(18 * t) * bell(t, 67, 0.44),
        0.25,
        14 + 9 * sin(t * 0.89) + 40 * bell(t, 57.93, 0.77) + 59 * smooth(t, 67.66, 69),
    )


def seated(t):
    chair_back()
    dad(t, father(t), lips("dad", t), True, 0.84)
    legs()
    chair_front()
    with group(509 + 2 * cos(4 * t), 476 + 5 * sin(t * 2), 0.88, -8 + sin(t * 4)):
        rose(t)
    resting_hand(t, True)


def gift(t):
    # The first detail outside is what Dad brought along.
    u = smooth(t, 41.76, 43.85)
    world(t, 1040, 555, 2.41, 11)
    z = 1.71 - 0.57 * u
    with camera(800, 400, z), group(1231 + 129 * u, -157 - 389 * u, -1, sy=1):
        seated(t)
    glow(753, 152, 539, "ffac47", 0.18)
    snow(t, True, 1, 0.89)
    winter_light(t)


def stride(t, far):
    # Heel contacts line up with the six footsteps in the sound edit. The
    # back foot is planted until the toe rolls over, never sliding on the snow.
    feet = [
        [(42.25, 19), (42.92, 317), (43.59, 519), (45.10, 603)],
        [(42.55, 158), (43.21, 432), (44.28, 682)],
    ][far]
    x, y = feet[0][1], 0
    r = 0
    for (begin, start), (end, stop) in pairwise(feet):
        travel = smooth(t, end - min(0.67, (end - begin) * 0.61), end)
        x += travel * (stop - start)
        y -= 37 * sin(travel * pi)
        r += 19 * sin(travel * pi * 2.03)
    return x, y, r


def young_walk(t):
    x = anim(
        t, (42.42, 12), (42.92, 165), (43.21, 274), (43.59, 363), (44.28, 482), (45.10, 567), (46, 575)
    )
    bounce = 5 * sin(t * 13) * smooth(t, 45.19, 43.61)
    y = 116 + bounce
    oval(x + 61, 733, 119, 16, "0c1e39", 0.68, 7)
    for j in [1, 0]:
        fx, fy, twist = stride(t, j)
        fy += 708 - 6 * j
        base = x + 40 + 65 * j
        mid = (base + fx) / 2 + 11 + max(0, 704 - fy) * 0.71
        # Trousers bend at the knees. Shoes lift on a heel pivot.
        ink_col = "111c33" if j else "253854"
        for radius, col in [(61, "0e1b30"), (56, ink_col)]:
            line(base, 436 + bounce, mid, 570 + bounce, col, radius)
            line(mid, 570 + bounce, fx, fy, col, radius - 5)
        with group(fx, fy, 1, twist):
            line(-21, -33, 17, -39, "85a8c5", 3, 0.59)
            shape(
                "M-28-16H21Q34 1 54 2Q72 7 62 23H-31Z",
                lg(12, -15, 18, 22, "513444", "171929", "081127"),
                "0b1527",
                3.1,
            )
            stroke("M23-9L37 1L52 6M-28 18L62 18", "bd8467", 2.4, 0.8)
            for i in range(3):
                line(15 + i * 6, -6 + i * 4, 25 + i * 5, -12 + i * 4, "d4b388", 2.5)
    with group(x, y, 0.35):
        with clip((-312, -144, 1114, 1163)):
            boy(t, child(t), lips("young", t), True, 0.94)
        for j in range(2):
            with group(
                16 if not j else 427,
                641,
                1,
                (1 if j else -1) * 10 * sin((t - 43.3) * 5.5) * smooth(t, 45.1, 43.6),
            ):
                shape(
                    "M-70 218L49 216L47 334Q42 393-2 389L-58 359Z",
                    lg(-68, 310, 47, 294, "a3544c", "f4af76"),
                    "3c1b32",
                    5,
                )
                stroke("M8 381L-8 333M36 360L31 334", "713543", 4)
                rect(-88, 234, 138, 79, "d6aa84", r=11)
                shape(
                    "M-87-59Q-90-183 36-120L64-48L63 265L-107 275Z",
                    lg(-33, -30, 47, 272, "395577", "12223f"),
                    "11192d",
                    5,
                )
                stroke("M-82 19L-89 236M-81 220L5 209L-43 192", "597b9a", 6)
        with group(186, 992, 0.84, 17 - 3 * cos(t * 3)):
            rect(-180, -35, 384, 265, "efc38c", r=3)
            text("WINTER CONCERT", 0, 27, 32, "653541", "book", 700, "center")
            star(9, 113, 46)
            for v in (-1, 1):
                line(-111, 99 * v + 107, 105, 99 * v + 107, "8b5844", 4, 0.65)
            # The folded score is pinched between the near forefinger and thumb.
            shape(
                "M-188-49Q-164-64-134-39L-104 9Q-101 37-132 31L-172-10L-190-13Z", "dc8a63", "713144", 4
            )
            stroke("M-131 4L-118 20", "f3c799", 4)
    breath(t, x + 114, 246, [43.83, 44.43], 1, 0.55)


def reunion(t):
    u = smooth(t, 43.2, 45.99)
    with camera(800 + 24 * u, 404 - 3 * u, 1.027 + 0.17 * u):
        setpiece(school)
        snow(t, amount=0.82)
        oval(1109, 722, 261, 21, "0f1a2b", 0.77, 11)
        with group(1237, 140, -0.445, sy=0.445):
            seated(t)
        breath(t, 1090, 311, [43.61, 44.77], -1, 0.55)
        young_walk(t)
    with layer(blur=7):
        stroke(f"M-83 624H{77 + 91 * u}Q{227 + 81 * u} 633 {236 + 93 * u} 887", "10192c", 41)
        line(0, 604, 151 + 35 * u, 606, "a2c4ca", 12)
    snow(t, True, 1, 1.21)
    winter_light(t)


def after_snow(t, scale=1):
    snow(t, True, 0.67, 0.83 * scale)
    winter_light(t)
    glow(993, 259, 757, "d87751", 0.108)


def by_ramp(t):
    where = 0 if t < 50 else 1 if t < 54.23 else 2 if t < 60 else 3 if t < 63 else 4
    a, b = [(45.22, 47.68), (51.53, 54.26), (54.15, 57.45), (60.11, 61.92), (64.23, 66.59)][where]
    u = ramp(t, a, b)
    v = smooth(u, -0.11, 1.15)
    x = [308 + 42 * u, 342 + 68 * u, 308 - 23 * u, 407 + 11 * u, 325 - 57 * u][where]
    y = [129 - 25 * u, 95 - 55 * u, -109 - 124 * v, 121 - 104 * u, -68 - 53 * u][where]
    z = [0.961 + 0.142 * u, 1.161 + 0.165 * v, 1.74 + 0.22 * v, 1.11 + 0.31 * u, 1.69 + 0.11 * u][where]
    # City behind, street lamp just outside his hair. Use more negative
    # space when he sees the mistake and looks down.
    version = [0, 51, 157, 15, 89][where]
    world(t, 452 - version * 0.21 + 37 * u, 330 - 38 * u, 2.71 + 0.35 * v, 9 + 3 * where)
    if where % 2 == 0:
        for i in range(15):
            xx = (131 * i + 33 * u) % 1600
            yy = 81 + i % 4 * 113 + 41 * cos(i + t * 0.37)
            oval(xx, yy, 19 + i % 4 * 5, 19 + i % 4 * 5, "ffe2ab", 0.073 + 0.03 * cos(t * 2 + i), 4)
    if where == 2:
        rect(0, 0, 1600, 800, lg(261, 683, 1517, 204, "0a1a392c", "0b1b35a5"))
    p = child(t)
    with group(x, y, z):
        boy(t, p, lips("young", t), True, 0.93)
        # A scattering of crystals caught on dark cloth.
        rng = Random(78)
        for j in range(27):
            k = rng.uniform(0.25, 1)
            oval(
                116 - 159 * k + p.lean,
                427 + k * 78 + rng.uniform(-5, 21),
                rng.uniform(1.7, 5.3),
                rng.uniform(0.8, 3.4),
                "f4f7f1",
                0.87,
            )
    glow(x + 256 * z, y + 269 * z, 462, "ffa872", 0.083)
    breath(
        t,
        x + (315 + p.lean) * z,
        y + (352 + 2.4 * p.tilt) * z,
        [
            45.3,
            45.96,
            46.51,
            47.19,
            51.79,
            52.49,
            53.19,
            53.85,
            54.8,
            55.32,
            56.13,
            56.59,
            56.94,
            57.42,
            60.36,
            61.12,
            61.64,
            64.45,
            65.08,
            65.82,
            66.28,
        ],
        1,
        0.784,
    )
    if where in [0, 1, 3, 4]:
        with (
            layer(blur=12),
            group(
                2130 - (62 * u if where != 3 else 39) - 17 * (where == 4), 91 - 38 * u, -1.67, sy=1.67
            ),
        ):
            dad(t, father(t), coat=True, blue=0.91)
        rect(1240, 0, 360, 800, lg(1240, 0, 1600, 0, "161a2900", "17122784"))
    if where == 3 or t > 65:
        with layer(blur=7), group(1228 - 106 * v, 825 - 62 * v, 1.39, -9 + 4 * u):
            rose(t)
    after_snow(t, 0.91)


def by_gym(t):
    where = 0 if t < 53 else 1 if t < 61 else 2
    u = ramp(t, *[(47.32, 49.55), (57.11, 60.29), (61.74, 64.56)][where])
    v = smooth(u, -0.19, 1.11)
    z = [1.02 + 0.109 * v, 0.954 + 0.173 * u, 1.29 + 0.186 * u][where]
    x = [1339 - 42 * u, 1325 + 21 * u, 1401 - 31 * u][where]
    y = [92 - 48 * u, 93 - 45 * v, 26 - 107 * u][where]
    world(t, 1150 - 87 * u, 296 + 14 * u, 2.41 + 0.39 * v, 8.1 + 2 * where)
    glow(981, 50, 789, "fac27e", 0.31)
    p = father(t)
    with group(x, y, -z, sy=z):
        chair_back()
        dad(t, p, lips("dad", t), True, 0.95)
        with group(521 + 4 * cos(t * 2), 579 + 7 * sin(t * 3), 0.92, -5 + 2 * sin(3 * t)):
            rose(t)
        resting_hand(t, True)
    breath(
        t,
        x - z * (319 + p.lean),
        y + (367 + 2.4 * p.tilt) * z,
        [47.77, 48.39, 48.87, 49.27, 57.4, 57.93, 58.38, 59.08, 59.6, 62.01, 62.46, 63.22, 63.85],
        -1,
        0.936,
    )
    if where < 2:
        with layer(blur=14), group(-398 - 61 * u, 201 - 43 * u, 1.47):
            boy(t, child(t), dress=True, blue=0.9)
    else:
        with layer(blur=11), group(-618 + 78 * u, 81, 1.74):
            boy(t, child(t), dress=True, blue=0.84)
    after_snow(t)


def shoulder(t):
    # Fingers come to rest on the far shoulder just below Evan's bow tie.
    # The top of the forearm stays behind him.
    with group(0, 0, 1, -2 * cos(t * 3), pivot=(12, 4)):
        oval(-24, 57, 113, 55, "27142b", 0.37, 13)
        shape(
            "M96 1Q80-14 35-32Q-39-45-80-8L-135 8Q-151 21-138 33L-119 34L-140 46Q-154 60-127 65Q-132 83-111 87L-61 86Q-19 102 37 64L83 58Z",
            lg(24, -23, 41, 84, "ffce92", "e39162", "a7504e"),
            "522539",
            4,
        )
        stroke("M-119 34Q-76 13-48 13M-127 66Q-87 48-55 43M-109 87L-56 69", "863744", 3)
        stroke("M-135 19Q-116 6-101 8M-79-6Q-37-33 13-24", "ffe5a6", 5)
        fill("M-54 89L-12 63L48 40L41 71L-4 89Z", "9b494b", 0.56)
        line(-86, 53, -79, 73, "875439", 14)
        line(-86, 53, -79, 73, "ffe69a", 9)
        rect(39, -54, 122, 151, "283849", r=5)
        rect(48, -46, 19, 137, "4f6570", r=3)
        line(60, -42, 60, 76, "b3bfa6", 4, 0.79)
        oval(116, 54, 11, 10, "84664d")
        oval(116, 51, 9, 7, "dcc18a")


def kindness(t):
    u = smooth(t, 66.33, 69.92)
    draw = smooth(t, 66.66, 67.67)
    lean = smooth(t, 67.41, 69.32)
    x = 197 + 109 * draw + 46 * lean
    y = 144 - 32 * lean
    xd = 1426 - 99 * draw - 55 * lean
    yd = 113 - 24 * lean
    p = child(t)
    q = father(t)
    world(t, 813 - 67 * u, 303 - 33 * u, 1.86 + 0.37 * u, 6.2 + 4 * u)
    glow(759, 378, 660, "ffbb69", 0.36)
    with camera(827 - 12 * u, 402 + 22 * u, 1.017 + 0.095 * u):
        with group(xd, yd, -0.929, sy=0.929):
            chair_back()
            dad(t, q, lips("dad", t), True, 0.85)
        hx = x + 439 + 379 * (1 - draw) + p.lean
        hy = y + 501 + (1 - draw) * 230 + 8 * sin(t * 2)
        # The cuff moves in an arc with the elbow as he leans in.
        cuff_x = hx + 121
        cuff_y = hy + 27
        elbow_x = xd + 4 - 53 * draw
        elbow_y = 793 - 78 * draw + 32 * lean
        with group(xd - 5, yd + 483):
            shape(
                "M91 188L81 21Q46-149-109-48Q-176 14-169 185L-201 302L28 293Z",
                lg(-151, 81, 66, 204, "182334", "394b55", "344652", "0f1d32"),
                "121525",
                4,
            )
            stroke("M75-2Q26-110-72-57", "a8b7ac", 5, 0.8)
            stroke("M56 69L-17 148L7 105L-38 124M-64 178L-101 234", "536874", 4)
            fill("M-19 183L-58 21L-73 59L-105 37L-95 94L-142 120L-181 255L-122 275Z", "121d33", 0.72)
        with group(cuff_x, cuff_y):
            dx = elbow_x - cuff_x
            dy = elbow_y - cuff_y
            sleeve = f"M-32-58 Q{dx * 0.51} {dy - 67} {dx - 80} {dy - 79} L{dx - 26} {dy - 104} Q{dx + 67} {dy - 118} {dx + 102} {dy - 63} Q{dx + 132} {dy + 42} {dx + 42} {dy + 90} Q{dx * 0.61} {dy + 136} -28 70Z"
            shape(
                sleeve,
                lg(dx * 0.41, dy - 111, dx * 0.4, dy + 114, "68838b", "394c5a", "1c2b41", "101b2e"),
                "111529",
                4,
            )
            stroke(
                f"M4-53Q{dx * 0.41} {dy - 65} {dx - 73} {dy - 79}L{dx - 19} {dy - 99}",
                "a7bcb4",
                4,
                0.67,
            )
            stroke(
                f"M{dx - 156} {dy - 57}L{dx - 99} {dy - 28}L{dx - 136} {dy - 37}L{dx - 71} {dy + 10} M{dx - 208} {dy + 18}L{dx - 101} {dy + 36}",
                "11192c",
                7,
                0.67,
            )
            stroke(f"M{dx + 26} {dy - 65} L{dx - 37} {dy - 44} L{dx + 3} {dy - 47}", "8ca5a2", 4, 0.63)
            line(22, -33, 10, 67, "142134", 6)
            line(27, -35, 15, 68, "506275", 3)
        with group(x, y, 0.966):
            boy(t, p, lips("young", t), True, 0.94)
        with group(hx, hy, 0.83, 11 * (1 - draw)):
            shoulder(t)
        with group(xd - 501 - 199 * draw, 685 + 107 * draw, 0.78, 4 + 9 * lean):
            rose(t)
    breath(t, xd - 320, yd + 318, [66.37, 66.91, 67.74, 68.42], -1, 0.74)
    breath(t, x + 319, y + 339, [66.77, 68.89], 1, 0.56)
    after_snow(t, 0.94)
