"""The Morning After, a wordless second scene. Allow the answer to arrive in pictures."""

from math import sin
from random import Random

import numpy as np
import skia as sk

from ink import (
    CACHE,
    FPS,
    H,
    W,
    bell,
    camera,
    canvas,
    clip,
    fill,
    finish,
    glow,
    group,
    lg,
    line,
    north,
    oval,
    poly,
    ramp,
    rect,
    setpiece,
    shape,
    smooth,
    star,
    stroke,
    text,
)
from memory import boat
from people import sami_head
from shoes import sneaker
from street import holdall


def nursery():
    rect(0, 0, W, H, lg(0, 300, 1600, 100, "3f5262", "796464", "b58354", "ffbb6b"))
    for i in range(12):
        x = i * 150
        rect(x, 0, 143, 780, lg(x, 0, x + 139, 0, "78413d", "7a4c47", "764745"), 0.63)
        rect(x, 0, 4, 776, "ffc381", 0.31)
        for y in (38, 551):
            oval(x + 17, y, 4, 4, "543634", 0.81)
    # Sunlit wall, a few folds creased into the pillows.
    for x, y, s, ang in [(428, 365, 1.06, -13), (1195, 346, -0.99, 8)]:
        with group(x, y, s, ang, sy=abs(s)):
            fill(
                "M-443-241Q-471-334-316-318C-68-279 361-332 372-281Q467 18 431 177Q560 293 461 303L340 276L-423 329Q-452 293-427 219L-431-169Z",
                lg(-318, 182, 310, -219, "574450", "ad7770", "e4ba90", "ffe3b3"),
            )
            fill("M-421-293Q-212-196 21-205L-290-203L-368-123L-424-128Z", "ffdf9c", 0.58)
            fill(
                "M-354 189L-212 156L-409 228L-346 254L41 140L135 190L328 269L406 256L371 151L322 131L442 157L393 87L424 46L290 93L276 54L330-163Q141-237-75-176Q-292-92-354 189Z",
                "87575a",
                0.36,
            )
            stroke("M-441-247L-393-280Q-153-274 264-304Q372-321 377-238L426 37", "fff2c7", 5, 0.68)
            stroke(
                "M-392-188Q-260-160-219-109M-395-76L-248-57L-287 12M261-225L178-146M-343 166L-173 130M273 61L416 0",
                "85484c",
                4,
                0.45,
            )
    glow(1467, 90, 619, "ffb65b", 0.63)


def little_sister(t):
    b = sin(2.48 * t)
    with group(1088, 337 + 2 * b, 0.89, 23 + 0.57 * b):
        oval(68, 78, 241, 144, "573443", 0.64, 17)
        shape(
            "M-148-76C-120-230 206-188 208 14Q221 135 117 174Q-51 219-130 108Q-166 54-148-76Z",
            lg(-76, -81, 165, 144, "ffc994", "ee996c", "ac5250", "632f42"),
            "582833",
            4,
        )
        fill("M-83 4L-95 51L-53 60L-76 42Z", "b95d43")
        stroke("M-92 48L-80 54", "82363c", 4)
        oval(30, 46, 47, 32, "db5253", 0.65, 17)
        stroke("M-35 1Q-5 29 36-1M-136-4Q-128 5-112 2", "451d2c", 6)
        stroke("M25 7L36 14M35-1L48 6", "451d2c", 3)
        stroke("M-36-39Q-10-48 24-46M-137-38L-118-33", "642837", 6)
        stroke("M-90 89Q-67 94-54 88", "7e3239", 4)
        stroke("M-79 102L-68 104", "ffb176", 2)
        # A curl and sleeping cheek in place of the hat.
        shape(
            "M-149-50Q-214-99-131-144Q-149-223-42-223Q60-266 157-174Q263-162 248-67Q303-2 256 43Q285 105 195 159L164 116L107 98Q100 49 115 19Q68 14 50-91Q21-22-59-49Q-8-58-19-97Q-72-61-149-50Z",
            lg(-71, 4, 180, -196, "281b2a", "311e27", "623237", "b96b43"),
            "291925",
            4,
        )
        stroke("M-136-141Q-147-215-43-220Q44-261 155-172Q258-161 245-65", "ffbe6e", 6)
        stroke("M-41-132Q-125-77-84-47Q-42-29-25-82Q-52-30-105-70", "44232b", 6)
        fill("M64-145Q118-137 186-98L215-33Q139-94 118-76L127-87L80-79Z", "995044", 0.46)
        oval(141, 52, 24, 34, "dc7a58")
        stroke("M132 38Q156 17 152 60", "884237", 4)
        glow(-134, -63, 156, "ffbd6e", 0.3)


def quilt():
    # A patchwork donated quilt, left corner turned down.
    boundary = "M-80 389Q138 373 317 487Q409 534 596 551Q663 555 839 471Q933 417 1047 522Q1122 564 1281 446Q1547 245 1724 403V883H-81Z"
    shape(
        boundary, lg(246, 633, 1424, 477, "234854", "4d7c79", "5fa29a", "39817d", "6faf94"), "254044", 5
    )
    with clip(boundary):
        for i in range(13):
            for j in range(5):
                with group(i * 162 + (j % 2) * 81 - 143, 386 + j * 81):
                    p = "M-81 0L0-81L81 0L0 81Z"
                    fill(p, ["2c6574", "489085", "60a295", "3c8281", "498c7a"][(i + 2 * j) % 5], 0.64)
                    stroke(p, "c8db9b", 1, 0.54)
                    if (i + j) % 3 == 0:
                        north(0, 0, 36, "d8c489" if i % 3 else "e4e5bf")
                        north(0, 0, 13, "438272")
                    else:
                        stroke("M-37 0H37M0 37V-37", "b5d9ae", 1, 0.4)
        fill(
            "M144 456Q364 778 647 714L852 532Q770 663 687 744L1041 605L895 852H41L-81 405Z",
            "092d47",
            0.28,
        )
        fill("M1070 676Q1282 481 1640 399L1605 607L1411 537L1135 750Z", "ffe68d", 0.19)
        fill("M1173 596L1127 597L1104 726L1095 633L941 661L806 784L1263 723Z", "164958", 0.4)
        rect(0, 386, 1600, 490, lg(300, 481, 344, 829, "101c3300", "032c47ae"), 0.76)
    fill(
        "M-69 390Q157 369 329 482Q473 545 600 541Q690 540 847 468Q950 418 1039 509Q1122 559 1277 438Q1539 248 1701 380V471Q1466 416 1361 511Q1107 699 980 578Q916 510 844 560Q659 724 353 610Q44 428-95 537Z",
        lg(56, 395, 1521, 486, "906466", "d7a16f", "f6cf8a", "dfa369", "ffe0a1", "ecc395"),
    )
    stroke(
        "M-74 411Q115 381 329 503Q600 639 849 495Q924 453 1033 529Q1174 607 1356 400Q1502 298 1686 389",
        "fff2bd",
        5,
        0.72,
    )
    stroke(
        "M-69 487Q62 439 342 583Q599 700 838 542Q921 484 1013 580Q1124 653 1311 511Q1470 383 1708 443",
        "b8543f",
        8,
        0.77,
    )
    stroke(
        "M-69 465Q90 421 342 565Q604 682 838 523Q921 465 1013 561Q1124 634 1311 492Q1470 364 1708 424",
        "a44a40",
        2.6,
        0.95,
    )


def rabbit(t):
    with group(822, 395 + 4 * sin(2 * t), 1.14, -7 + 0.4 * sin(2.23 * t)):
        for i, d in [(-23, -18), (20, 21)]:
            with group(i, 1, 1, d):
                oval(0, -54, 21, 73, lg(-22, -106, 14, -47, "f9dfaa", "d8ad7c", "ad745d"))
                oval(2, -58, 11, 53, "bc785e")
                stroke("M-9-90Q-13-39-2-18", "ffe6aa", 2)
        oval(4, 74, 44, 59, "98614c")
        oval(0, 5, 71, 59, "935441")
        oval(0, 2, 69, 55, lg(19, -56, -5, 66, "fff4c5", "dcab79", "9d614f"))
        for x in [-28, 23]:
            oval(x, 0, 6, 8, "372632")
            oval(x - 1, -2, 2, 3, "fff2bb")
        stroke("M-11 15L5 29M5 15L-10 28", "7e443a", 3.5)
        stroke("M-47-5Q-54 28-7 48", "825240", 1.5, 0.53)
        oval(54, 85, 18, 34, "b58760")


def motes(t, amount=1):
    rng = Random(73)
    for i in range(92):
        x, y, v, k = (
            rng.uniform(0, 1730),
            rng.uniform(-120, 909),
            rng.uniform(0.1, 0.6),
            rng.uniform(0.75, 3.5),
        )
        xx = x - 7 * t + 14 * sin(t * v + i)
        yy = y - 2 * t + 16 * sin(0.56 * t + i)
        q = 0.51 + 0.49 * sin(0.9 * t + i)
        oval(xx, yy, k, k, "fff8cd", 0.73 * q * amount, k * 0.56)
    with group(57 * sin(t * 0.37), 0):
        fill("M1207-31H1392L527 876H89Z", lg(1278, 0, 385, 852, "fff3b536", "ffde8c05"), amount)
        fill("M1475-38H1643L1043 886H714Z", lg(1553, 43, 942, 842, "ffe09e57", "ffc66a09"), amount)


def sleeping(t):
    u = ramp(t, 0, 6.55)
    with camera(752 + 66 * u, 359 + 51 * u, 1.40 - 0.38 * smooth(u), -1.92 + 1.71 * u):
        setpiece(nursery)
        little_sister(t)
        oval(506, 371, 289, 191, "492433", 0.51, 22)
        with group(
            503, 309 + 3 * sin(t * 1.75), 1.093, angle=-21 + 0.49 * sin(1.74 * t), pivot=(224, 240)
        ):
            sami_head(t, bl=0, concern=-0.18, tilt=0, wet=False, light=0.8)
        rabbit(t)
        with group(0, -4.3 * sin(t * 1.84)):
            setpiece(quilt)
            # Small hand gathering quilt.
            with group(677, 535, 1.18, angle=-23):
                shape(
                    "M-41 27Q-68-8-48-22Q-30-36 0-32Q24-33 44-19Q61-9 54 13Q49 32 37 20Q23 40 14 25Q2 43-13 32Q-26 43-42 22Z",
                    lg(-6, -29, 3, 36, "ffc180", "e4885d", "a84c43"),
                    "753438",
                    2,
                )
                stroke("M-21-6Q-14 4-13 31M8-12L14 25M33-11L37 17", "9b453d", 2)
                stroke("M-40-18Q-9-37 30-19", "ffdfa1", 4)
        glow(1345, 48, 650, "ffc75d", 0.56 + 0.09 * sin(0.97 * t))
        glow(1226, 398, 467, "ffd184", 0.31)
        motes(t)


def room():
    rng = Random(32)
    rect(-10, 0, 1620, 809, lg(101, 253, 1557, 39, "3c3347", "76564e", "bc804e", "ffce78"))
    for x in range(0, 1701, 162):
        rect(x, 0, 7, 420, "56363a", 0.47)
        rect(x + 9, 0, 3, 419, "ffc488", 0.44)
    rect(0, 310, 1600, 109, lg(0, 338, 3, 411, "382b32", "573534", "322434"))
    rect(0, 310, 1600, 10, "de9961", 0.76)
    # Worn, blue-green front door.
    rect(268, -23, 971, 459, "2c2534")
    rect(321, -23, 849, 418, lg(369, 119, 1096, 251, "163348", "356269", "457977", "367171"))
    for x in (388, 792):
        rect(x, -40, 306, 326, "214452")
        fill(poly([(x + 1, 284), (x + 39, 244), (x + 273, 244), (x + 306, 284)]), "80a98a")
        rect(x + 33, -63, 235, 312, lg(x, 67, x + 262, 201, "254d58", "335d61", "54817c"))
        line(x + 2, 278, x + 301, 278, "9ec7a3", 3)
        line(x + 301, 0, x + 301, 284, "bbbf8d", 4)
    for x in [211, 1211]:
        rect(x, -30, 86, 442, lg(x, 0, x + 86, 0, "573837", "9b6647", "725144", "9d664a"))
        rect(x + 21, 0, 11, 409, "613e3c")
        rect(x + 50, 0, 6, 410, "d7965c")
    for y in (363, 372, 394):
        line(321, y, 1169, y, "14283a", 4, 0.72)
    line(322, 399, 1165, 399, "ffe5a9", 7)
    glow(937, 398, 377, "ffca6d", 0.71, 34)
    # Floorboards and the morning rectangle.
    rect(0, 415, 1600, 402, lg(71, 714, 1224, 559, "55333a", "af6947", "e99953", "f3b867"))
    for x in range(-1600, 2601, 182):
        X = (x - 816) * 1.54 + 816
        line(x, 415, X, 808, "583137", 3.6, 0.64)
        line(x + 4, 415, X + 6, 808, "f5c675", 2.1, 0.49)
    for y in [466, 537, 633, 765]:
        line(0, y, 1600, y, "683039", 4, 0.5)
        line(0, y + 4, 1600, y + 4, "ffce82", 2, 0.48)
    for i in range(256):
        x = rng.uniform(-12, 1610)
        y = rng.uniform(416, 820)
        line(
            x,
            y,
            x + rng.uniform(21, 113),
            y + rng.uniform(-2, 2),
            "592932" if i % 3 else "ffd383",
            rng.uniform(0.7, 3.4),
            rng.uniform(0.09, 0.19),
        )
    fill(
        "M1528-60H1620V801H-64V550L647 432Z",
        lg(932, 45, 887, 808, "fbda8103", "ffe68022", "ffdd9063"),
        0.78,
    )
    fill("M0 415L329 412L215 802H0Z", "061830", 0.34)
    fill("M0 663L0 714L1433 625L1607 617V574Z", "6e4243", 0.15)
    # Mother’s overnight bag, a room tag and a conspicuously small set of boots.
    with group(-66, -238, 1.66):
        holdall(145, 429, 2.02)
    with group(205, 277, 0.88, -9):
        stroke("M-5 9Q-28-89-8-121Q39-158 15-14", "5a3c3b", 7)
        stroke("M-6 5Q-28-88-5-120Q39-155 15-14", "ffc880", 2.5)
        shape(
            "M-44-7L-16-47H27L56-4L55 87H-46Z",
            lg(-42, -27, 41, 93, "ffdc8d", "efad58", "a55435"),
            "55323b",
            4,
        )
        oval(6, -20, 9, 9, "754538")
        text("6", 4, 66, 83, "412a34", "serif", 600, "center")
        line(-34, 73, 44, 73, "a74236", 4)
    # Toddler's little purple boots.
    for i in range(2):
        with group(1282 + i * 128, 406 + i * 51, 1.02, 2 * i):
            oval(43, 82, 121, 19, "6f3c3b", 0.69, 7)
            shape(
                "M-66-77Q-36-95 42-80L40 15Q147 12 130 77L-58 74Z",
                lg(-51, 61, 55, -58, "552e45", "a65258", "e99576"),
                "63313d",
                4,
            )
            stroke("M-56-74L-43 61M59 24Q122 28 122 60", "ffbd80", 4)
            rect(-71, -95, 126, 27, "d97c6b", r=8)
            oval(-9, -94, 61, 9, "6e3d4b")
            rect(-61, 63, 192, 24, "552f40", r=5)
            rect(-61, 66, 192, 6, "f2be84", r=3)
            north(1, -13, 19, "ffe4a2")
    # The folded boat now sits on dry boards.
    with group(1123, 428, 0.66, -2.1):
        oval(-51, 4, 154, 18, "612f37", 0.56, 9)
        boat()


def by_the_door(t):
    u = smooth(t, 6.74, 14.1)
    with camera(806 + 56 * (1 - u), 485 - 81 * u, 1.53 - 0.48 * u, -1.6 + 0.98 * u):
        setpiece(room)
        glow(1528, 301, 640, "ffc46a", 0.53)
        # Light pours over the empty sneakers as a cloud clears.
        fill(
            "M-26 529L1464 47L1681-5L1689 736L104 824Z",
            lg(520, 239, 1622, 681, "ffefb000", "fff3becc"),
            0.27 + 0.12 * u,
        )
        with group(-155 * u, 0):
            fill("M1533 40L1680 40L1372 821H1044Z", "6b3729", 0.21, 7)
        oval(789, 631, 432, 58, "502137", 0.62, 29)
        for i in range(2):
            with group(
                758 + i * 223,
                491 + i * 80,
                -1.57 - i * 0.17,
                angle=4.1 if i == 0 else -4.2,
                sy=1.53 + i * 0.18,
            ):
                oval(82, 70, 182, 18, "512536", 0.74, 12)
                oval(63, 65, 129, 9, "301b26", 0.79, 5)
                sneaker(0, False, False, True)
        # A dribble of water and a small bright caustic in the boards.
        for x, y, w in [
            (524, 710, 13),
            (574, 708, 4),
            (480, 716, 7),
            (609, 690, 5),
            (956, 699, 16),
            (975, 701, 6),
        ]:
            oval(x, y, w, w * 0.45, "73363f", 0.83)
            oval(x, y - 2, w * 0.79, w * 0.28, "90715b")
            line(x + 1, y - 3, x + w * 0.7, y - 3, "fff7be", 1.5, 0.87)
        glow(1520 - 85 * u, 345, 628, "ffcb6f", 0.52)
        glow(947 - 129 * u, 692, 413, "ffc858", 0.21, 48)
        star(959, 696, 28, "fff0a9", bell(t, 11.62, 0.25))
        fill("M1603 662L1620 862H-47V756Z", lg(0, 719, 0, 804, "4b1b3600", "32192977"))
        motes(t, 0.63)
        glow(1212, 154, 614, "ffdf97", 0.21 + 0.14 * sin(t * 0.55))


DURATION = 15


def message(t):
    if t < 6.94:
        sleeping(t)
    else:
        by_the_door(t)
    finish(t, 0.078)
    rect(0, 0, W, H, "140f1d", max(1 - smooth(t, -0.05, 0.93), smooth(t, 13.8, 15)))


def dawn_score():
    from mix import SR, band, clock, felt, hall, put, sf, soft, string, tau

    # A resolve for the two-note question from the first film.
    t = clock(DURATION)
    y = np.zeros((len(t), 2), dtype=np.float32)
    for sec, k, v in [
        (0.41, 69, 0.88),
        (1.68, 64, 0.76),
        (2.87, 62, 0.72),
        (3.02, 53, 0.6),
        (4.34, 57, 0.72),
        (5.49, 65, 0.73),
        (6.98, 46, 0.87),
        (7.23, 53, 0.89),
        (7.51, 57, 0.69),
        (7.72, 62, 0.76),
        (8.01, 65, 0.57),
        (9.34, 69, 0.73),
        (10.86, 53, 0.63),
        (11.05, 60, 0.60),
        (11.36, 65, 0.64),
        (11.57, 69, 0.68),
        (11.83, 72, 0.42),
    ]:
        put(y, sec, felt(k, v), pan=(k - 60) * 0.019)
    for sec, k, d, p in [
        (1.9, 38, 6.8, -0.35),
        (2.3, 45, 8.2, 0.48),
        (4.51, 53, 7.44, -0.62),
        (6.1, 34, 6.33, 0.25),
        (6.44, 50, 6.1, -0.32),
        (8.88, 41, 6.26, 0.21),
        (9.41, 48, 6.1, -0.44),
        (9.85, 57, 5.2, 0.45),
    ]:
        put(y, sec, string(k, d, 0.83, p), p)
    # The rain has stopped. Finches outside the window.
    for sec, p, f in [
        (0.23, -0.65, 2100),
        (1.42, 0.49, 2418),
        (5.23, -0.63, 2174),
        (8.57, 0.71, 2273),
        (12.31, -0.41, 2121),
    ]:
        for i in range(3):
            u = clock(0.11 + i * 0.033)
            h = f * (1 + 0.14 * i) + 387 * np.sin(u * 32 + i) + 164 * np.sin(57 * u)
            angle = np.cumsum(tau * h / SR)
            x = (np.sin(angle) * 0.84 + 0.16 * np.sin(angle * 2)) * np.sin(np.pi * u / u[-1]) ** 1.81
            put(y, sec + 0.212 * i, x, p, 0.0057 - 0.001 * i)
    for k in range(2):
        y[:, k] += band(len(t), 62, 391) * 0.0024 + band(len(t), 510, 4910) * 0.00067
    y = hall(y, 2.72, 0.034, 3610, 0.68)
    y *= soft(t, 0, 0.46)[:, None] * soft(t, 14.98, 12.35)[:, None]
    y *= min(0.73 / np.abs(y).max(), 0.052 / np.mean(y * y) ** 0.5)
    sf.write(CACHE / "dawn.wav", y, SR, subtype="PCM_24")


ALT = """WEBVTT

00:00:00.350 --> 00:00:03.950
[Birds sing over a gentle piano melody]

00:00:07.300 --> 00:00:10.850
[The melody returns]

00:00:12.200 --> 00:00:14.800
[Piano fades]
"""


def render():
    import shutil
    import subprocess

    import ink
    from poster import export
    from render import PUBLIC

    dawn_score()
    surface = canvas(1600)
    message(12.68)
    export(surface, "by-the-door", 1100)
    ink.c.clear(sk.ColorRED)
    fmt = "rgba" if surface.makeImageSnapshot().tobytes()[0] == 255 else "bgra"
    enc = subprocess.Popen(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-pix_fmt",
            fmt,
            "-s",
            "1600x800",
            "-r",
            "24",
            "-i",
            "-",
            "-i",
            str(CACHE / "dawn.wav"),
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-preset",
            "medium",
            "-crf",
            "19",
            "-threads",
            "7",
            "-g",
            "48",
            "-vf",
            "scale=out_color_matrix=bt709,format=yuv420p,hqdn3d=1.8:1.5:2.9:2.4",
            "-colorspace",
            "bt709",
            "-color_primaries",
            "bt709",
            "-color_trc",
            "bt709",
            "-c:a",
            "aac",
            "-b:a",
            "160k",
            "-movflags",
            "+faststart",
            "-metadata",
            "title=By the Door",
            "-metadata",
            "artist=Chalkmile",
            str(CACHE / "by-the-door.mp4"),
        ],
        stdin=subprocess.PIPE,
    )
    try:
        for i in range(round(DURATION * FPS)):
            ink.c.clear(ink.rgb("120f1b"))
            message(i / FPS)
            enc.stdin.write(surface.makeImageSnapshot().tobytes())
    finally:
        enc.stdin.close()
        code = enc.wait()
    if code:
        raise RuntimeError("Could not encode By the Door")
    shutil.copyfile(CACHE / "by-the-door.mp4", PUBLIC / "by-the-door.mp4")
    (PUBLIC / "by-the-door.en.vtt").write_text(ALT)


if __name__ == "__main__":
    render()
