"""The old send and the near miss. These are all in-world screens."""

from math import cos, sin

from desk import over_shoulder
from dialogue import voice
from ink import (
    anim,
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
    ramp,
    rect,
    ring,
    setpiece,
    shape,
    smooth,
    stroke,
    text,
)
from rain import office

NIGHT = "0a1727"
GOLD = "ffd588"
TEAL = "9bf2d6"
IVORY = "f1f9ec"
LIGHT = "afd3d3"


def logo(x, y, t, playing=False):
    with group(x, y):
        if playing:
            op = voice("ai", t)[0]
            for i in range(-2, 3):
                h = 6 + op * (32 - 9 * abs(i)) * (0.82 + 0.18 * cos(t * 18 + i * 0.9))
                line(12 * i, -h, 12 * i, h, GOLD, 6)
        else:
            north(-5, 2, 31, GOLD)
            north(17, -17, 11, GOLD)
        text("Northstar AI", 57, 16, 48, IVORY, "sans", 640)


def screen():
    # Glazed monitor, some of it outside the frame. No explanatory overlays.
    rect(1, 5, 1442, 842, "040718", 0.6, r=31, blur=15)
    rect(-4, -3, 1440, 842, lg(109, 48, 1405, 676, "799897", "1c2b40", "507079"), r=33)
    rect(0, 0, 1430, 831, lg(44, -33, 1392, 814, "132c3a", "08121d", "0d1625"), r=31)
    rect(34, 32, 1362, 756, lg(44, -33, 1392, 753, "163e4c", "102e3d", "0f2534", "142337"), r=7)
    oval(711, 16, 7, 7, "040c1d")
    oval(710, 14, 3, 2, "31536e")
    line(39, 34, 1385, 34, "7aa9af", 1.2, 0.42)
    line(35, 33, 35, 785, "8ba5b2", 1.2, 0.48)
    glow(334, 222, 486, "58aaa1", 0.105)


def glass(t, drift):
    with clip((35, 33, 1360, 754)):
        # Faint reflections of the window and moving lights in the anti-glare coating.
        for j in range(95, 804, 63):
            with group(-100 + drift, 0, angle=-11):
                rect(851, -10 + j * 1.17, 584, 28, "93c5c6", 0.024)
        with group(drift * 1.65, 0):
            fill("M8 0H336L86 806H-250Z", lg(105, 0, 150, 806, "b0ede314", "84dddd02"))
            fill("M369 0H419L173 806H118Z", "bbe8d5", 0.025)
            glow(1111, 168, 214, "ffcc75", 0.09)
        rect(0, 0, 1440, 790, lg(198, 127, 1175, 683, "bdebd609", "eee2c600", "ecdf9f0f"))
        for y in range(36, 787, 4):
            line(37, y, 1396, y, "98e2e5", 0.81, 0.045)
        for x, y, r in (
            (1285, 222, 18),
            (1307, 334, 35),
            (1230, 390, 26),
            (1354, 410, 44),
            (1240, 107, 25),
        ):
            oval(x + drift, y, r, r, "ffd591", 0.056, 6)
    glow(36, 222, 119, "50b7cc", 0.17, 369)
    glow(1298 + drift, 345, 222, "ffbe7c", 0.08 + 0.018 * sin(t * 2))


def monitor_foreground(u):
    setpiece(over_shoulder, offset=179 + 25 * u)
    glow(1455, 171, 380, "f5894a", 0.24)
    glow(432, 762, 513, "328797", 0.14)


def little_bed(x, y):
    with group(x, y):
        rect(-32, -7, 65, 21, IVORY, r=4)
        rect(-40, -22, 7, 47, IVORY, r=3.5)
        rect(26, 4, 8, 21, IVORY, r=3)
        oval(-22, -18, 8, 8, IVORY)
        rect(-10, -24, 42, 17, IVORY, r=6)


def neighbourhood(t=None, search=False):
    # These are yesterday's three destinations. Their distance is visible at a glance.
    with clip("M0 11Q0 0 14 0H631Q647 0 647 14V350Q647 367 631 367H15Q0 367 0 351Z"):
        rect(0, 0, 649, 367, lg(0, 4, 640, 320, "2a5b64", "21424f", "2c525a"))
        for x in range(-135, 821, 71):
            for y in range(-80, 454, 52):
                with group(333, 169, angle=-19, pivot=(333, 169)):
                    rect(x + 3, y, 62, 46, "36626b" if (x + y) % 3 else "264957", 0.9, 4)
        stroke("M160-55Q222 68 309 116T441 315L502 414", "112f43", 43)
        stroke("M160-55Q222 68 309 116T441 315L502 414", "235272", 31)
        for route in (
            "M-40 174L179 98L300 199L691 72",
            "M367-30L329 87L428 161L651 225",
            "M67 396L172 272L182 98L155-21",
            "M-15 231L651 333",
            "M539 418L494 259L554-61",
        ):
            stroke(route, "618790", 7, 0.63)
            stroke(route, "8aa0a0", 1.5, 0.73)
        for i, (x, y) in enumerate(((113, 175), (519, 164), (337, 314))):
            if search:
                continue
            progress = 1 if t is None else smooth(t, 2.39 + 0.22 * i, 2.66 + 0.22 * i)
            if progress < 0.001:
                continue
            oval(x, y, 31 * progress, 6, "0c2430", 0.5, 3)
            with group(x, y - 38 * (1 - progress), progress * (1 + 0.12 * sin(progress * 3.14159))):
                shape(
                    "M0 0C-9-20-55-51-55-88 A55 55 0 1 1 55-88 C55-51 11-20 0 0Z", "173746", "f7c575", 4
                )
                little_bed(0, -87)
        if search:
            # The search sends a ripple through the streets. Individual homes
            # light up as the scan passes them.
            for i in range(3):
                r = (t * 319 + 199 * i) % 597
                ring(345, 188, r, r, TEAL, 5, 0.6 * (1 - r / 597) ** 2)
            for i, (x, y) in enumerate(
                (
                    (61, 305),
                    (113, 82),
                    (416, 162),
                    (577, 94),
                    (217, 258),
                    (344, 301),
                    (490, 259),
                    (184, 147),
                    (340, 96),
                    (573, 274),
                    (50, 154),
                    (272, 46),
                )
            ):
                pulse = 0.5 + 0.5 * cos(7 * t + x / 48 + y / 86)
                glow(x, y, 43, "8af1cf", 0.18 + 0.5 * pulse)
                oval(x, y, 8 + pulse * 4, 8 + pulse * 4, TEAL, 0.43 + 0.4 * pulse)
            u = smooth(t, 28.35, 28.81)
            if u:
                with group(416, 179, u):
                    glow(0, -25, 136, GOLD, 0.52)
                    shape(
                        "M0 0C-9-20-55-51-55-88 A55 55 0 1 1 55-88 C55-51 11-20 0 0Z",
                        "173746",
                        "f7c575",
                        4,
                    )
                    little_bed(0, -87)
    outline(0, 0, 647, 367, "729596", 2, 0.6, r=13)


def yesterday(t):
    u = ramp(t, 2.36, 4.84)
    office(t, 0.21)
    with camera(747 + u * 31, 423 + u * 18, 1.015 + 0.105 * u, 2.12 - 0.78 * u), group(44, 2):
        setpiece(screen)
        logo(132, 143, t)
        text("Yesterday", 1248, 159, 42, LIGHT, "sans", 520, "right")
        line(103, 216, 1287, 216, "629198", 2, 0.72)
        with group(638, 255, 0.966):
            neighbourhood(t)
        text("3 beds", 118, 405, 128, IVORY, "sans", 650, tracking=-3)
        text("3 addresses", 127, 485, 58, LIGHT, "sans", 510)
        # A check mark for a message that has already left Maya's desk.
        with group(160, 600):
            oval(0, 0, 34, 34, "2a5e5e")
            ring(0, 0, 32, 32, TEAL, 2.8)
            stroke("M-14 0L-4 12 17-11", TEAL, 5)
            text("Sent to Nadia", 56, 16, 46, TEAL, "sans", 600)
        glass(t, -68 + 48 * u)
    monitor_foreground(u)


def initial_result(t):
    u = ramp(t, 0, 1.78)
    office(t, 0.33)
    with camera(703 + 66 * u, 408 - 12 * u, 1.012 + 0.085 * u, -1.88 + 0.81 * u), group(24, 5):
        setpiece(screen)
        logo(130, 143, t, True)
        text("Yesterday", 1253, 159, 45, LIGHT, "sans", 540, "right")
        line(103, 205, 1280, 205, "69969c", 2, 0.58)
        text("Emergency housing", 119, 301, 49, LIGHT, "sans", 530)
        text("3 beds", 113, 465, 158, IVORY, "sans", 650, tracking=-5.4)
        for i in range(3):
            x = 802 + 152 * i
            k = smooth(t, 0.03 + i * 0.24, 0.33 + i * 0.24)
            if k:
                with group(x, 399 + (1 - k) * 45, 1.14 * k):
                    glow(0, 0, 95, GOLD, 0.20)
                    rect(-58, -60, 116, 122, "225663", r=25)
                    outline(-58, -60, 116, 122, GOLD, 2, 0.89, 25)
                    little_bed(1, -1)
        bright = smooth(t, 1.04, 1.44)
        rect(118, 537, 549, 102, "72d9b8", 0.84 + 0.16 * bright, r=17)
        text("Send to Nadia", 166, 604, 50, "102c38", "sans", 660)
        with group(591, 589):
            stroke("M24-13V7H-21M-6-8L-21 7L-6 22", "123d44", 6)
        cursor(705 - 246 * bright, 692 - 77 * bright, 1)
        glow(513, 592, 220, "66f4be", 0.2 * bright, 87)
        glass(t, 30 - 69 * u)
    monitor_foreground(u)


def shelter_search(t):
    u = ramp(t, 25.8, 29.47)
    k = smooth(t, 28.38, 29.45)
    office(t, 0.19)
    with camera(766 - 43 * u, 404 + 21 * u, 1.02 + 0.07 * u, 1.68 - 1.31 * u), group(40, 7):
        setpiece(screen)
        logo(128, 144, t)
        text("Shelter search", 1255, 157, 43, LIGHT, "sans", 550, "right")
        line(104, 208, 1286, 208, "81a5ac", 2, 0.59)
        with group(650, 241, 0.976):
            neighbourhood(t, True)
        text("1 room", 110, 388, 124, IVORY, "sans", 650, tracking=-4)
        text("1 adult  ·  2 kids", 120, 478, 56, TEAL, "sans", 575, a=smooth(t, 26.29, 26.87))
        text("Tonight", 120, 559, 50, LIGHT, "sans", 560)
        height = voice("may", t)[0]
        for i in range(31):
            amt = 3 + height * 28 * (0.52 + 0.48 * cos(i * 0.75 + t * 2)) * (1 - k)
            line(126 + 14 * i, 640 - amt, 126 + 14 * i, 640 + amt, GOLD, 6, 0.8)
        glow(204, 615, 256, "ffb662", 0.135 * height, 135)
        glass(t, -102 + 34 * u)
    monitor_foreground(u)


def cursor(x, y, a):
    with group(x, y, 1.22, -12):
        shape("M0 0L1 46L14 34L24 53L32 48L24 30L41 29Z", "faf4df", NIGHT, 3 * a)


def preview(t):
    """One continuing move from the incoming draft to the send control."""
    u = ramp(t, 72.55, 76.52)
    arrive = smooth(t, 72.51, 72.89)
    target = smooth(t, 75.28, 76.38)
    office(t, 0.26)
    with (
        camera(
            745 + 21 * u + 12 * target,
            398 + 12 * u + 10 * target,
            1.005 + 0.071 * u + 0.05 * target,
            -2.27 + 1.68 * u,
        ),
        group(17, 2),
    ):
        setpiece(screen)
        logo(138, 139, t, True)
        pill("Draft", 605, 139, 168, GOLD)
        # This status is always visible, including to a viewer watching without audio.
        text("Not sent", 1261, 155, 45, LIGHT, "sans", 550, "right")
        line(103, 211, 1287, 211, "629198", 2, 0.72)
        with group(0, 18 * (1 - arrive)):
            for i, (y, txt, start) in enumerate(
                (
                    (309, "Yes. They’re expecting", 72.76),
                    (398, "all three of you.", 73.54),
                    (492, "Get on the bus.", 74.97),
                )
            ):
                reveal = smooth(t, start, start + 0.31)
                if reveal:
                    text(
                        txt,
                        122,
                        y + (1 - reveal) * 11,
                        81,
                        IVORY if i < 2 else "ffe5b2",
                        "sans",
                        570 if i < 2 else 640,
                        tracking=-1.8,
                        a=reveal,
                    )
        # The mouse never clicks. The matching return symbol cuts to the physical key.
        bright = smooth(t, 75.41, 75.85)
        rect(662, 545, 589, 99, "65c9b1", 0.81 + 0.19 * bright, 18)
        line(678, 548, 1234, 548, "d1ffe2", 2.5, 0.32 + 0.34 * bright)
        text("Send to Nadia", 727, 610, 49, "082e3a", "sans", 660)
        with group(1170, 595):
            stroke("M24 -13V7H-21M-6-8L-21 7L-6 22", "123d44", 6)
        with clip((35, 33, 1360, 754)):
            cursor(
                anim(t, (72.5, 602), (73.07, 628), (74.92, 660), (75.76, 1106), (76.35, 1111)),
                anim(t, (72.5, 815), (73.8, 804), (74.92, 756), (75.72, 616), (76.35, 612)),
                1,
            )
        glow(1071, 616, 255, "95ffb6", 0.14 * bright, 100)
        glass(t, 38 - 91 * u)
    monitor_foreground(u)


def pill(words, x, y, w, color):
    rect(x - w / 2, y - 34, w, 69, color, 0.088, 16)
    outline(x - w / 2, y - 34, w, 69, color, 2, 0.75, 16)
    text(words, x, y + 14, 39, color, "sans", 640, "center")
