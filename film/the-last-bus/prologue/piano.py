"""An upright, a concert piano and the small hands at both keyboards."""

from math import atan2, cos, degrees, hypot, sin

import ink
from ink import camera, clip, fill, glow, group, lg, line, mix, oval, pulse, rect, shape, smooth, stroke

from .light import dust, pool
from .music import CONCERT, PRACTICE

WHITE = 111
C = 685
NOTE = {0: 0, 1: 0.5, 2: 1, 3: 1.5, 4: 2, 5: 3, 6: 3.5, 7: 4, 8: 4.5, 9: 5, 10: 5.5, 11: 6}
LEFT = [
    (0.16, 48, 1.80),
    (0.175, 55, 1.80),
    (0.19, 59, 1.80),
    (8.984, 53, 10.43),
    (8.998, 57, 10.43),
    (9.012, 60, 10.43),
]


def key_x(midi):
    octaves, n = divmod(midi - 60, 12)
    return C + WHITE * (7 * octaves + NOTE[n])


def depression(t, on, off):
    return pulse(t, on - 0.071, on + 0.008, off - 0.023, off + 0.089)


def pressed(t, stage):
    score = CONCERT if stage else PRACTICE
    out = {m: depression(t, on, off) for on, m, off, _ in score if on - 0.1 < t < off + 0.1}
    if not stage:
        for on, m, off in LEFT:
            out[m] = depression(t, on, off)
        out[67] = depression(t, 9.37, 9.83)
        out[65] = depression(t, 9.64, 10.11)
    return out


def ivory(t, stage):
    depth = pressed(t, stage)
    wood = (
        ["152435", "050812", "151521", "070b18"] if stage else ["a8582e", "613023", "361824", "6b3726"]
    )
    rect(-650, -800, 3010, 2100, lg(615, -65, 746, 690, *wood))
    rect(-650, 123, 3000, 593, "141224")
    line(-650, 730, 2450, 730, "070f1a" if stage else "893725", 25)
    line(-650, 718, 2450, 718, "ffc67e", 5, 0.84)
    for j in range(-12, 18):
        x = C + j * WHITE
        m = 60 + 12 * (j // 7) + [0, 2, 4, 5, 7, 9, 11][j % 7]
        h = 24 * depth.get(m, 0)
        y = 634 + h
        with group(x):
            rect(-54, 178, 108, 513, lg(0, 621, 0, 691, "f7cc95", "ba845c", "623b40", "371f2c"), r=6)
            rect(
                -53,
                135,
                106,
                y - 133,
                lg(0, 139, 0, 646, "45303a", "c18c6a", "f6cf99", "ffefc4" if not stage else "fff2db"),
                r=5,
            )
            line(-52, 183, -52, y - 6, "ffda9e", 2.7, 0.86)
            line(52, 190, 52, y - 9, "7d4a40", 3, 0.76)
            rect(-54, 171, 108, y - 163, lg(-55, 282, 55, 292, "65493733", "eddecc08", "6747524f"), r=7)
            stroke(f"M-53 {y - 1}L-50 {y + 4}H48L52 {y - 2}", "fff4cf", 5.6, 0.97)
            line(-48, y + 9, 48, y + 9, "512838", 3, 0.69)
            if h:
                rect(-54, 143, 108, y - 144, "261633", 0.0058 * h)
                oval(-47, y - 9, 13, 41, "72433b", 0.014 * h, 10)
            for k in range(4):
                a = 146 * j + 133 * k
                u = 34 * sin(a)
                v = 507 + 100 * cos(a)
                line(u, v, u + 1.1, v + 5 + sin(k + 4 * j) * 12, "a36c52", 1.65, 0.29)
    for k in range(-2, 3):
        for offset in [1, 3, 6, 8, 10]:
            key = 60 + 12 * k + offset
            x = key_x(key)
            h = 16 * depth.get(key, 0)
            y = 351 + h
            with group(x):
                fill(f"M-32 148L-29 {y}L-7 {y + 74}L92 {y + 70}L58 151Z", "442133", 0.41, 9)
                rect(-35, 127, 70, 268, "211320", r=7)
                rect(
                    -35,
                    159,
                    70,
                    235,
                    lg(-38, y - 3, 43, y + 27, "55353a", "301e2e", "150d1a", "30202b"),
                    r=6,
                )
                rect(
                    -30,
                    114,
                    60,
                    y - 112,
                    lg(
                        -22,
                        127,
                        13,
                        368,
                        "100d16",
                        "291822",
                        "5c3940" if not stage else "35405d",
                        "151222",
                    ),
                    r=7,
                )
                line(-30, 161, -30, y - 7, "f9ba75", 3.2, 0.92)
                line(28, 167, 28, y - 8, "e5b386", 2, 0.64)
                stroke(f"M-30 {y - 3}Q-28 {y + 5}-17 {y + 4}H21L29 {y - 1}", "ffc780", 4, 0.93)
                line(-30, y + 9, -30, 387, "ad6b4b", 3)
                line(-15, y - 27, 17, y - 27, "f5bf92", 2, 0.37)
    # Damper felt, hand-polished brass and mirrored black keys.
    rect(-650, 105, 3070, 34, "6d172b")
    line(-650, 136, 2380, 136, "b9473b", 5)
    rect(-650, 138, 3060, 102, lg(0, 134, 0, 235, "0c0c18ba", "140b1b00"))
    for j in range(-10, 18):
        x = C + j * WHITE
        rect(x - 54, -111, 106, 195, "f7c196", 0.08)
    rect(-650, 38, 3040, 70, lg(18, 36, 18, 109, *wood))
    rect(-650, 46, 3030, 11, lg(-125, 31, 1900, 44, "ad6834", "ffe694", "a76536", "edb768", "633327"))
    line(-650, 91, 2430, 91, "dba469", 2.8, 0.88)
    rect(-650, 0, 2931, 140, lg(-80, 100, 1980, 19, "1d142b66", "3006031a", "1a0d2476"))
    rect(-650, 137, 3060, 591, lg(-17, 409, 1841, 637, "4024386e", "ff9f4809", "41203c44", "1c284672"))
    pool(137, 38, 421, 0.43)
    glow(1560, 304, 520, "5da3cb", 0.16 if not stage else 0.39)


def finger(base, tip, width, curl, adult=False, band=False, thumb=False):
    bx, by = base
    dx = tip[0] - bx
    dy = tip[1] - by
    length = max(36, hypot(dx, dy))
    with group(bx, by, 1, degrees(atan2(dx, -dy))):
        w = width
        d = length
        m = 0.54 * d
        a = curl * w * 0.34
        joint = (
            f"M{-w * 1.06} 39Q{-w * 1.06 + a} {-m / 2} {a - w} {-m} "
            f"Q{-w * 0.88} {-d + w * 1.7} {-0.89 * w} {-d + w}C{-0.92 * w} {-d - 8} {0.8 * w} {-d - 10} {0.91 * w} {-d + w}"
            f"Q{0.9 * w} {-d + w * 1.53} {a + w * 0.92} {-m}Q{w * 1.02 + a} {-m * 0.41} {w * 1.03} 40"
        )
        shape(
            joint,
            lg(
                -w,
                -d * 0.68,
                w,
                -d * 0.7,
                *(
                    ["804140", "ca765a", "f2ae83", "f7b789", "c06a55"]
                    if adult
                    else ["904247", "e8946c", "ffd49a", "ffce93", "e37e58"]
                ),
            ),
            "632834",
            3,
        )
        with clip(joint + "Z"):
            glow(6, -m - 8, 57, "fff0a1", 0.23)
            oval(a - 3, -m + 6, w, 16, "ac3842", 0.20, 12)
            fill(
                f"M{-w} {-m}L{a - w * 0.37} {-m - 15}L{a - w * 0.72} {-m - 3}L{-w} {-w * 0.7}Z",
                "8a4141",
                0.4,
            )
            stroke(
                f"M{-w * 0.55 + a} {-m}q{w * 0.38} -7 {w * 0.85} -5M{-w * 0.56 + a} {-m + 9}q13 -7 27 -6",
                "9c4b41",
                2.4,
                0.68,
            )
            if not thumb:
                stroke(
                    f"M{-w * 0.4} {-d + w * 2.06}Q-4 {-d + w * 1.91} {w * 0.56} {-d + w * 2.07}",
                    "984c44",
                    2.4,
                    0.76,
                )
            stroke(
                f"M{w * 0.51} {-d + w * 0.22} Q{w * 0.86} {-d + w * 0.53} {w * 0.77} {-d + w * 1.25}",
                "fff0b2",
                3,
                0.77,
            )
            if band:
                with group(0, -m * 0.54, 1, -3):
                    rect(-w * 1.6, -9, w * 3.2, 28, "80313a")
                    rect(
                        -w * 1.6,
                        -11,
                        w * 3.2,
                        24,
                        lg(-w, 0, w, 0, "92622e", "f5bc55", "fff7b2", "df9440", "87411c"),
                    )
                    line(-w, -10, w, -10, "fff2be", 3.7)
                    line(-w, 11, w, 11, "fabc5a", 3)
        with group(-1, -d + 10, w / 41):
            shape(
                "M-23 15Q-22 0-3 0Q21-1 23 14L22 44Q17 59-16 55Q-27 50-23 15Z",
                lg(1, 0, 0, 56, "ffdfa8", "f9c098", "e68a75", "cf6956"),
                "ac584d",
                2.4,
            )
            fill("M-19 9Q0-3 19 9L20 14Q0 5-19 14Z", "fff1cb")
            stroke("M-15 16L-15 32M-11 12L-6 11", "fff3cd", 4, 0.81)


def hand(t, x, y, points, side=1, scale=1, dress=False, adult=False):
    # Animate from knuckles towards the keys. Tips stay attached while a
    # depressed key travels. The palm hides the far ends of the finger joints.
    with group(x, y, scale * side, sy=scale):
        ends = [((ex - x) / scale * side, (ey - y) / scale) for ex, ey in points]
        roots = [(-126, 149), (-107, 17), (-34, 0), (46, 12), (113, 46)]
        for (a, b), (ex, ey) in zip(roots, ends, strict=True):
            line(a + 17 * side, b + 29, ex + 17 * side, ey + 39, "22142a", 81, 0.34, 15)
            oval(ex + 9 * side, ey + 31, 33, 29, "4a2330", 0.27, 9)
        oval(16, 153, 211, 188, "151326", 0.49, 28)
        fill(
            "M-166 127Q-136 80-134 21L-93 16L-20 8L59 18L124 49L135 177L-41 270L-125 233Z",
            "ce7758" if adult else "eda474",
        )
        for i in [4, 3, 2, 1, 0]:
            finger(
                roots[i],
                ends[i],
                [45, 37, 39, 37, 31][i],
                [-0.37, -0.29, 0.26, 0.52, 0.61][i],
                adult,
                adult and i == 3,
                i == 0,
            )
        palm = "M-165 127Q-147 106-143 54Q-120 13-74 44Q-53 12-28 19Q-9 15 3 45Q42 3 82 58Q110 37 142 71Q175 169 141 268L145 351L-69 359Q-73 284-139 238Q-172 204-179 131Z"
        fill(
            palm,
            lg(
                -139,
                114,
                151,
                56,
                *(
                    ["b65c4f", "d78760", "e2966c", "f0aa76", "994c4b"]
                    if adult
                    else ["d77c55", "f4a36b", "ffc688", "f4af75", "c7684d"]
                ),
            ),
        )
        for i, (a, b) in enumerate(roots[1:]):
            color = (
                ["bd674e", "da8a62", "d88963", "b36151"]
                if adult
                else ["eb9868", "feb77d", "f6ac74", "dd8964"]
            )[i]
            oval(a, b + 19, 32 if i < 3 else 26, 39, color, 0.99, 7)
            oval(a, b + 23, 25, 25, "fce6a1", 0.19, 9)
            with group(a, b):
                stroke("M-17-4Q-4-10 6-6", "883840", 1.85, 0.34)
                fill("M-14 30Q-4 12 13 29L1 24Z", "ffe2a6", 0.53)
        fill(
            "M-160 157Q-102 96-53 90Q-111 123-91 214L-43 292L63 355H-69Q-74 291-138 228Z",
            "8c3e45",
            0.41,
        )
        stroke("M-166 166Q-163 214-127 245Q-79 282-69 368M145 84Q173 168 141 268L145 351", "5d2536", 4)
        stroke("M-146 119Q-133 100-113 91M147 116Q154 161 149 192", "ffe7a2", 5.5, 0.72)
        for i, (a, b) in enumerate(roots[1:]):
            oval(a, b + 29, 29, 14, "cb5b46", 0.42, 9)
            stroke(f"M{a - 16} {b + 12} Q{a - 1} {b - 1} {a + 17} {b + 11}", "fbd198", 3, 0.75)
            stroke(f"M{a + 11} {b + 35} L{a + 6} {b + 38}", "924443", 2, 0.66)
            if adult:
                stroke(f"M{a - 3} {b + 56}Q{a + 15} 143 {a * 0.52 + 19} 222", "874045", 4.6, 0.28)
        with group(39, 296 + 3 * sin(t * 3), 1, -8):
            rect(-155, -36, 310, 249, "f4d09d" if dress else "513044", r=38)
            rect(
                -162,
                -16,
                315,
                274,
                lg(
                    -112,
                    21,
                    131,
                    21,
                    *(["1d253f", "445d74", "192239"] if dress else ["643045", "b65636", "f6ad58"]),
                ),
                r=35,
            )
            for i in range(20):
                line(-130 + i * 14, -10, -133 + i * 14, 64, "ffd799", 2, 0.5)
            line(-150, 66, 146, 62, "421e34", 7)


def performance(t, stage):
    pressed_keys = pressed(t, stage)
    sharp = (
        pulse(t, 39.45, 39.726, 41.8, 42.38)
        if stage
        else pulse(t, 1.21, 1.468, 2.21, 2.74) + pulse(t, 8.19, 8.947, 10.29, 10.85)
    )

    def pos(m, h, base):
        strike = 0
        for on, key, off, _ in CONCERT if stage else PRACTICE:
            if key == m:
                strike += pulse(t, on - 0.173, on + 0.005, off, off + 0.204)
        hit = pressed_keys.get(m, 0.0)
        return key_x(m), h + (base - h) * strike + hit * (16 if m == 63 else 24)

    x, y = pos(62, 409, 465)
    xx, yy = pos(63, 231, 294)
    fingers = [
        pos(60, 539, 566),
        (mix(x, xx, sharp), mix(y, yy, sharp)),
        pos(64, 394, 464),
        pos(65, 442, 497),
        pos(67, 488, 528),
    ]
    for i, (dx, dy) in enumerate([(115, -14), (0, 0), (64, -23), (72, -14), (66, -13)]):
        x, y = fingers[i]
        fingers[i] = (x + sharp * dx, y + sharp * dy)
    if 9.05 < t < 10.43:
        for i, n, on, off in [(3, 67, 9.37, 9.83), (2, 65, 9.64, 10.11)]:
            touch = pulse(t, on - 0.22, on, off, off + 0.25)
            x, y = fingers[i]
            fingers[i] = (mix(x, key_x(n), touch), mix(y, 462, touch) + 24 * depression(t, on, off))
    return fingers, 949 + 86 * sharp + 4 * sin(t * 2.3), 640 - 95 * sharp + 4 * sin(t * 4)


def keys(t, stage=False):
    if stage:
        z = smooth(t, 39.38, 41.97)
        cx = 868 - 58 * z
        cy = 403 - 69 * z
        scale = 1.57 + 0.25 * z
        roll = -12 + 6 * z
    elif t > 13:
        z = smooth(t, 14.43, 16.44)
        cx = 701 + 156 * z
        cy = 402 + 103 * z
        scale = 1.16 + 0.62 * z
        roll = -6.4 + 4.2 * z
    elif t < 4:
        z = smooth(t, -0.55, 2.39)
        cx = 848 + 28 * z
        cy = 442 - 56 * z
        scale = 1.32 + 0.153 * z
        roll = 7.3 - 2.3 * z
    else:
        z = smooth(t, 8.1, 10.54)
        cx = 820 - 116 * z
        cy = 402 + 23 * z
        scale = 1.28 - 0.31 * z
        roll = 5.9 - 1.9 * z
    with camera(cx, cy, scale, roll):
        ink.c.skew(-0.06, 0.0)
        ivory(t, stage)
        if t < 2.53:
            lift = smooth(t, 1.79, 2.5)
            press = depression(t, 0.16, 1.8)
            x = 153 - 130 * lift
            y = 661 + 426 * lift
            left = [
                (x + 421, y - 118 + press * 23),
                (x + 199, y - 214 + press * 23),
                (x + 92, y - 248),
                (x - 95, y - 211),
                (x - 244, y - 176 + press * 23),
            ]
            hand(t, x, y, left, -1, 1.21, adult=True)
        if 8.0 < t < 11:
            u = smooth(t, 8.22, 8.98)
            f = 510 * (1 - u)
            points = [
                (666, 527 + 29 * u + f),
                (563, 427 + f),
                (463, 427 + 28 * u + f),
                (363, 461 + f),
                (241, 490 + 34 * u + f),
            ]
            hand(t, 395 - 39 * (1 - u), 693 + f, points, -1, 1.11, adult=True)
        fingers, x, y = performance(t if t < 14 or stage else t - 15.20, stage)
        hand(t, x, y, fingers, 1, 1, dress=stage)
        glow(880, 160, 640, "ffcd72", 0.13)
    rect(0, 0, 1600, 800, lg(0, 80, 0, 800, "0c0d20ad", "240e1800", "120a2100", "1815316b"))
    dust(t, 29)
