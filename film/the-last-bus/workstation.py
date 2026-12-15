"""At Evan’s desk. Every insert is something the character can actually see."""

from math import sin

from incident import GOLD, IVORY, LIGHT, TEAL, cursor, glass, screen
from ink import (
    bell,
    camera,
    fill,
    glow,
    group,
    layer,
    lg,
    line,
    north,
    outline,
    oval,
    ramp,
    rect,
    shape,
    smooth,
    stroke,
    text,
)
from oncall import screen as phone
from oncall import tabletop
from rain import office


def hand(t):
    # Right hand, palm down. Each finger curves out from its knuckle. The
    # index moves first, flexing as it makes contact with the trackpad.
    skin = lg(-67, -422, 226, 88, "ffdbb4", "e8a082", "b56e6b", "7d5058")
    edge = "3b202e"
    shape(
        "M-158 89Q-172-59-158-132L-80-251L140-211Q218-189 208-43L156 154L179 428L-108 458L-95 278L-127 160Z",
        skin,
        edge,
        5,
    )
    touch = bell(t, 22.30, 0.097)
    for i, (x, y, deg, size) in enumerate(
        [(153, -141, 21, 0.72), (88, -187, 11, 0.94), (6, -225, 2, 1.0), (-96, -208, -13, 0.98)]
    ):
        lift = (11.2 if i == 3 else 4.5) * touch
        with group(x, y + lift, size, deg + (2.7 if i == 3 else 0.32) * touch):
            # Leave the outline open where each finger meets the back of the hand.
            finger = "M-50 15L-44-193Q-41-240-8-247Q29-249 38-218Q48-189 40-152L48-76L46 3"
            fill(finger, lg(-47, -229, 48, -212, "ffdcba", "efa88b", "cb7d6c", "a45956"))
            stroke(finger, edge, 4.2)
            fill("M-47-152L-32-164L-33-86L-12-41L-36 28L-48 42Z", "ffdbad", 0.41)
            stroke(
                "M-38-151Q0-166 30-152M-22-145L9-146M-31-64Q-7-74 17-65M-29-60L5-60", "a55a56", 3, 0.71
            )
            shape(
                "M-32-183L-32-212Q-19-239 15-229L30-217L31-187Q4-169-32-183Z",
                lg(-32, -221, 15, -173, "ffe7cc", "f5bbab", "d1877c"),
                "b27069",
                2.2,
            )
            stroke("M-27-213Q-21-231 15-225", "ffe8ca", 5)
            stroke("M-45-193Q-41-240-8-247Q19-249 27-238", "b2e1d3", 6, 0.78)
            oval(1, 6, 43, 36, "e39a81", 0.87, 7)
            oval(-14, -4, 22, 29, "ffce9e", 0.46, 8)
    fill(
        "M-158-177Q-115-216-66-194Q-29-231 9-211Q48-195 74-181L122-153L176-118L182 65L98 222L-81 211L-142 8Z",
        skin,
    )
    # Thumb, heel and tendons.
    shape(
        "M-116 47Q-153 2-206-19L-292-97C-325-120-374-66-346-23L-274 80L-179 184Q-155 231-90 245",
        lg(-329, -75, -127, 211, "ffdfb7", "eba482", "b26c61", "7d4155"),
        edge,
        4.2,
    )
    fill("M-129 39L-89 106L-52 207L-110 164L-164 88L-168 27Z", "e4997f")
    stroke("M-212-12Q-237 8-248 35M-241 46L-226 30M-139 26Q-105 65-97 101", "b2685f", 4, 0.7)
    fill("M-86-148L-30-34L-9 101L-69-59ZM31-146L52-49L55 72L13-81Z", "ffd8ab", 0.25)
    stroke("M-311-106Q-364-101-354-57M-149-192L-134-118", "fff0cd", 5, 0.75)
    # A soft ribbed cuff, pushed up from the heel of the hand.
    shape(
        "M-166 173Q-124 190 172 146L208 394L-151 450Z",
        lg(-167, 184, 202, 262, "4b6a73", "233a4b", "132139"),
        "102235",
        5,
    )
    for x in range(-144, 163, 13):
        line(x, 188 - x * 0.109, x + 11, 314 - x * 0.123, "789394", 3.3, 0.49)
    shape(
        "M-211 302Q-194 258-94 282Q21 302 177 239Q227 246 238 297L232 331Q279 401 272 483L329 804L-204 838Z",
        lg(-195, 237, 314, 621, "344e5c", "1b2d3e", "091828"),
        "051221",
        7,
    )
    stroke("M-197 307Q60 359 222 265M-201 399Q-107 336 59 370", "708a8e", 6, 0.69)
    fill("M-175 332Q-46 367 163 305L-32 366L-141 371Z", "0e1e31", 0.84)


def reach(t):
    u = smooth(t, 21.46, 22.18)
    v = ramp(t, 21.58, 22.67)
    with camera(812 - 80 * v, 426 - 46 * v, 1.09 + 0.09 * v, -9 + 6 * v):
        rect(-109, -122, 1914, 1210, lg(0, 219, 1348, 308, "5d423f", "5a4139", "29283a"))
        with group(1290, -263, 0.9, 8):
            phone(86.2 + t, 0)
        with group(-14, 0, 1, -4):
            rect(-78, -197, 1198, 950, "050f20", 0.8, 43, 19)
            rect(
                -80, -220, 1177, 946, lg(0, -48, 754, 744, "73909b", "446279", "233045", "364359"), r=42
            )
            rect(-100, -52, 1186, 442, "0c1524", r=23)
            for j, row in enumerate(("QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM")):
                for i, ch in enumerate(row):
                    x = 25 + i * 99 + j * 46
                    y = 9 + j * 88
                    rect(x, y, 88, 79, "030b19", r=11)
                    rect(x + 2, y, 84, 71, lg(x, y, x + 20, y + 63, "2f455c", "162337"), r=9)
                    text(ch, x + 42, y + 43, 26, "c3dadd", "sans", 520, "center")
            for x, w in [(-199, 182), (8, 154), (181, 595), (797, 112), (927, 126)]:
                rect(x, 283, w, 77, "020819", r=10)
                rect(x + 1, 284, w - 3, 68, "283a4d", r=10)
            outline(118, 420, 683, 281, "132132", 4, 0.83, 16)
            line(135, 704, 782, 704, "95acb9", 2, 0.69)
            glow(1008, 412, 45, "ffbc75", 0.76)
            oval(1008, 412, 7, 6, "ffdc83")
        with group(1112 - 350 * u, 1291 - 390 * u, 0.99 + 0.08 * (1 - u), -16 + 7 * u):
            oval(7, -31, 313, 407, "081322", 0.74, 53)
            hand(t)
        glow(444, 137, 691, "7ae9da", 0.17)
        glow(1390, 546, 361, "ffb562", 0.16)


def file_contents(t):
    screen()
    rect(35, 33, 1360, 106, "0a2133", 0.43)
    north(99, 86, 27, GOLD)
    text("NORTHSTAR", 156, 97, 33, GOLD, "sans", 670, tracking=5.1)
    text("19:48", 1174, 100, 40, IVORY, "mono", 500, "right")
    entered = smooth(t, 22.55, 22.89)
    with layer(entered), group(0, 54 * (1 - entered)):
        text("Nadia Rahal", 105, 236, 69, IVORY, "sans", 640, tracking=-1.4)
        text("Harbor House  /  Room 6", 1323, 229, 46, LIGHT, "sans", 580, "right")
        line(104, 275, 1321, 275, "bce3dc", 2, 0.45)
        for i, (when, label, state, tint) in enumerate(
            [("19:42", "Room list", "Available", TEAL), ("19:46", "Night desk", "On hold", GOLD)]
        ):
            y = 354 + i * 116
            at = 23.42 + i * 0.56
            emphasis = 0.65 * bell(t, at, 0.35) + 0.65 * bell(t, 24.69, 0.34)
            rect(95, y - 61, 1237, 95, tint, 0.045 + emphasis * 0.086, 11)
            rect(96, y - 61, 8, 95, tint, 0.82, 4)
            text(when, 139, y + 10, 60, tint, "mono", 560)
            text(label, 447, y + 8, 51, IVORY, "sans", 590)
            text(state, 1253, y + 7, 55, tint, "sans", 620, "right")
            glow(200, y - 13, 163, tint, emphasis * 0.21, 104)
        line(104, 538, 1321, 538, "bce3dc", 2, 0.34)
        text("AI DRAFT   /   NOT SENT", 112, 606, 30, GOLD, "sans", 665, tracking=3.1)
        text("“Get on the bus.”", 109, 699, 62, IVORY, "sans", 600)
        picked = smooth(t, 36.58, 36.73)
        depth = 6 * bell(t, 36.61, 0.054)
        y = 576 + depth
        with group(0, y):
            rect(829, 0, 488, 135, "081c29", 0.42, 13)
            rect(829, -4, 488, 135, "65c4ac", 1 - picked, 13)
            rect(829, -4, 488, 135, "123c46", picked, 13)
            outline(829, -4, 488, 135, TEAL, 2.3, 0.81, 13)
            text("Take case", 1074, 80, 55, "10303b", "sans", 660, "center", a=1 - picked)
            text("Evan (you)", 1073, 58, 52, IVORY, "sans", 660, "center", a=picked)
            text("ON CALL", 1077, 102, 32, TEAL, "sans", 690, "center", 4.1, a=picked)
            glow(1091, 61, 288, "71e0c0", 0.26 * bell(t, 36.7, 0.12), 126)
        if t < 28:
            move = smooth(t, 23.23, 23.81)
            read = smooth(t, 23.89, 24.33)
            cursor(841 - 489 * move + 5 * read, 640 - 284 * move + 121 * read, 1)
        else:
            move = smooth(t, 35.94, 36.54)
            cursor(375 + 876 * move, 457 + 222 * move + depth, 1)


def case_arrives(t):
    u = ramp(t, 22.55, 25.29)
    v = smooth(t, 23.47, 25.42)
    with camera(799 - 94 * v, 406 - 23 * v, 1.004 + 0.074 * u + 0.224 * v, -3.12 + 2.12 * u):
        office(t)
        with group(184 - 79 * u, 56 - 17 * u, 0.855 + 0.066 * u):
            file_contents(t)
            glass(t, 29 * u)
        # Edge of the chair. It recedes as we move closer to the two records.
        with layer(blur=12), group(-294 * u, -24 * u):
            fill(
                "M-85-32Q76-44 95 51Q204 39 191 134Q229 169 184 216L192 350L153 434Q281 438 302 534Q461 659 446 1023H-93Z",
                lg(90, 210, 292, 670, "0a1121", "141927", "0a1423"),
            )
            stroke("M114 219L208 211Q247 219 231 289", "8fadaf", 10, 0.52)
            stroke("M98 443Q150 447 232 507L268 544Q164 473 62 500", "557b83", 17, 0.68)
        glow(1478, 563, 429, "ff984f", 0.21)


def take_case(t):
    u = ramp(t, 36.02, 37.78)
    with camera(
        882 + 15 * u, 502 + 11 * u, 1.45 + 0.094 * u + bell(t, 36.61, 0.078) * 0.019, 2.3 - 1.17 * u
    ):
        office(t)
        with group(0):
            file_contents(t)
            glass(t, 52 + 78 * u)
        glow(1336, 473, 313, "ff9c54", 0.23)
    # Silhouette of the engineer's shoulder fills the extreme near plane.
    with group(-57 * u, 0), layer(blur=17):
        fill("M-89 311Q44 422 281 468Q558 501 554 901H-133Z", lg(47, 423, 146, 697, "26364b", "07152a"))
        stroke("M-28 361Q55 436 283 471Q493 517 528 657", "537278", 10, 0.61)


def handoff(t):
    # Same desk and line as the pickup, now seen from the engineer's seat.
    u = ramp(t, 45.10, 47.0)
    with camera(756 + 35 * u, 399 + 12 * u, 1.04 + 0.058 * u, 3.5 - 2.1 * u):
        tabletop()
        with group(1113, -3, 0.925, 7.1):
            rect(-252, 13, 553, 951, "030b1b", 0.86, 102, 15)
            phone(86.45 + t, 0)
        glow(1117, 465, 557, "5ccbb7", 0.19 + 0.06 * sin(t * 3))
        with group(1498 - 46 * u, 1018 - 74 * u, 0.84, -11):
            oval(14, -202, 282, 334, "030817", 0.56, 58)
            hand(t)
    rect(0, 0, 1600, 800, "050d1b", smooth(t, 46.76, 46.98))
