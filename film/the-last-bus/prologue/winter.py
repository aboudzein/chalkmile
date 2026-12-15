"""Three visits to the school office. Hold the frame across changes of month."""

from math import sin
from random import Random

from ink import (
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
from .home import chair_back
from .keepsakes import star
from .light import dust, snow
from .memory import accessible
from .recital import parent


def dates(month):
    with group(0, 0, 1, 3):
        fill("M-173-110H182V151H-200Z", "301a2e", 0.4, 9)
        rect(-186, -141, 372, 301, "532939", r=9)
        for k in range(7):
            rect(-191, -157 + k * 4, 371, 280, "ba925c", r=6)
            rect(-189, -157 + k * 4, 371, 276, "ffe6ba", r=4)
        rect(-189, -157, 371, 113, ["912533", "a23b31", "246365"][month], r=4)
        text(["JAN", "FEB", "MAR"][month], -4, -66, 79, "fff3d0", "sans", 800, "center", 4)
        for side in (-1, 1):
            with group(111 * side, -143):
                for j in range(3):
                    x = j * 17
                    oval(x, 0, 7, 8, "1a1e29")
                    line(x, -33, x, 0, "ad9a74", 6)
                    line(x - 1, -33, x - 1, 0, "fff4bc", 2)
        for j in range(5):
            for k in range(7):
                day = j * 7 + k - 2 + month
                x = -145 + 47 * k
                y = -17 + 31 * j
                if not 0 < day <= [31, 28, 31][month]:
                    continue
                text(str(day), x, y, 25, "523441", "mono", 600, "center")
                if day <= 12 - month:
                    line(x - 13, y - 1, x + 9, y - 18, "a73937", 4, 0.71)
                    line(x - 11, y - 14, x + 5, y - 1, "a73937", 3, 0.81)
                elif day == 13 - month:
                    ring(x, y - 9, 22, 18, "ad372b", 4)


def counter(month):
    rect(0, 0, 1600, 800, lg(69, 714, 1481, 295, "342136", "a3573b", "ddb67f", "934a3b", "452334"))
    rect(744, 0, 818, 477, "351f32")
    seasons = [("4e617d", "a0cbd6"), ("976456", "ffdfa6"), ("6d979d", "ffe593")]
    rect(780, 0, 739, 466, lg(871, 16, 1320, 430, *seasons[month]))
    for x in (788, 1033, 1289, 1511):
        rect(x, 0, 21, 530, "542e39")
    line(777, 238, 1518, 238, "532f39", 29)
    for j in range(9):
        line(777, j * 41, 1513, j * 41, "653538", 8, 0.52)
        line(783, j * 41 + 8, 1513, j * 41 + 8, "ffdf96", 11, 0.47)
    rect(47, -16, 564, 584, "41253a", r=16)
    rect(70, -2, 521, 548, "bf8e62")
    for j in range(6):
        with group(195 + 240 * (j % 2), 91 + j // 2 * 152, 1, 9 * sin(j * 3)):
            rect(-98, -81, 209, 194, "e3c593", r=4)
            for k in range(10):
                line(-79, -59 + k * 12, 66, -59 + k * 12, "61403e", 2.3, 0.6)
            oval(0, -85, 10, 11, "9c4835")
    rect(0, 480, 1600, 320, lg(0, 476, 0, 728, "986039", "663236", "321729"))


def plans(month, t):
    # Same star and the outlines of the hall identify his plan before a
    # viewer could read the signatures.
    rect(-241, -173, 489, 404, "392533", 0.61, 12, 16)
    for i in range(month * 3 + 1):
        with group(0, 0, 1, 1.9 * i):
            rect(-246, -184, 480, 382, "ac774a", r=5)
            rect(-239, -181, 475, 381, "efd19a", r=5)
    rect(-246, -192, 476, 382, lg(-221, -192, 175, 185, "fff7c9", "f8dc99", "dfa062"), r=5)
    text("Gym entrance", -195, -116, 47, "22384d", "book", 700)
    star(181, -149, 25)
    line(-207, -94, 187, -94, "ad7042", 3)
    if month == 0:
        accessible(-148, -5, 53)
        rect(22, -53, 150, 113, "dfb369")
        stroke("M-80-26H-54V68H49V22H124", "246c69", 10)
        fill("M113 5L150 23L112 44Z", "1f645d")
        text("6 PM – 9 PM", -152, 113, 42, "903227", "sans", 800)
    else:
        text("Volunteers", -190, -43, 38, "38324c", "sans", 700)
        r = Random(73)
        for j in range(4):
            y = 5 + 49 * j
            line(-185, y, 157, y, "8b673d", 2)
            with group(-176, y):
                for k in range(9):
                    shift = 15 * k
                    with group(shift, 0, 1, -8 * sin(k * 2.7)):
                        stroke(
                            f"M-3-8Q-5 {-8 - r.randint(3, 27)} 8-11T14-6Q18-24 27-12",
                            "22446d",
                            3.4,
                            0.87,
                        )
        if month == 2:
            with group(9, 28, 0.89, -13):
                rect(-181, -55, 363, 110, "f4d589", 0.94)
                outline(-181, -54, 364, 104, "236049", 8, 0.95, 6)
                outline(-171, -44, 344, 83, "236049", 2, 0.89, 3)
                text("APPROVED", 0, 20, 60, "236049", "narrow", 800, "center", 1.7)
    # Both thumbs pin the page to a bundle of folded plans.
    for side in (-1, 1):
        with group(221 * side, 37, side, sy=1):
            shape(
                "M13-24Q64-62 74-17L69 82L14 131L-7 74L13 20L-34-9Q-55-45-33-45Q-21-46 13-24Z",
                lg(37, -38, 73, 124, "ffcb8a", "de7d55", "a34947"),
                "743440",
                4,
            )
            stroke("M-30-37L1-21M33-28L58-27", "ffe3a4", 6)
            stroke("M42 22L65 6M35 43L64 28", "823e41", 4)
            shape("M10 83L78 71L98 279H-17Z", "79403b" if month != 1 else "17324b", "21192d", 4)


def office(t):
    month = int(t >= 73.23) + int(t >= 74.012)
    start = [72.50, 73.23, 74.012][month]
    u = ramp(t, start, start + 0.94)
    up = smooth(t, start - 0.08, start + 0.33)
    with camera(800 + 7 * u, 407 + 8 * u, 1.032 + 0.021 * u):
        with layer(blur=4):
            setpiece(counter, month)
            if month < 2:
                with clip((779, 0, 709, 412)):
                    snow(t, amount=0.69 - 0.31 * month)
        glow(1243, 126, 731, "ffcc74", 0.43)
        if month == 2:
            with group(1453, 94, -0.71, sy=0.71):
                chair_back()
                dad(t, Acting(0.91, 0.27, blink(t, 74.15), 5 - 6 * u, 0.36, 0.55), blue=0.22)
        elif month == 1:
            with layer(blur=2.7):
                for j in range(2):
                    with group(1221 + 209 * j, 327 - 52 * j, 0.88, 3 - 6 * j):
                        parent(5 + j, t)
        with group(591 - 65 * month, 65 + 4 * month, 0.963):
            p = Acting(
                -0.36,
                0.01,
                blink(t, 72.58, 73.27, 74.01),
                4 - 7 * up - 0.7 * month,
                0.1,
                0.04 + 0.36 * (month == 2),
                0.71 - 0.14 * month,
                3 * sin(t * 6),
                0,
                14 * sin(4 * t),
            )
            boy(t, p, dress=month == 1, blue=0.31)
        with group(829 + 23 * month, 653 - 154 * up + 23 * month, 0.907, -4 + 4 * month + 2 * u):
            plans(month, t)
        # The same narrow counter each month. Someone actually has to agree
        # to stay and run the door, with their name against the date.
        rect(-24, 664, 1660, 156, lg(0, 663, 0, 760, "ed8742", "8c3725", "211627"))
        rect(-8, 682, 1612, 11, "f2ae62")
        rect(-8, 706, 1610, 27, "28182a")
        with group(298, 415, 1.19, -5):
            dates(month)
        with group(304, 626):
            rect(
                -244, -63, 484, 117, lg(-181, -53, 212, 39, "773a25", "e6ad51", "b77940", "422134"), r=6
            )
            rect(-234, -56, 465, 98, "242237", r=7)
            text("SCHOOL OFFICE", 0, 11, 44, "f4c47d", "sans", 700, "center", 2.3)
        with layer(blur=6), group(1552, 214, 1.81, -8):
            oval(28, 0, 103, 142, "24162b")
            oval(47, 364, 169, 336, "261a2b")
        glow(321, 68, 543, "f9a656", 0.24)
    dust(t, 71)
