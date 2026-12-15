"""At Maya’s desk, the very next call. The ring starts under her preceding line."""

from math import sin
from random import Random

from ink import (
    bell,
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
    stroke,
    text,
)
from oncall import handset_icon
from timing import EVAN_RING, NADIA_PICKUP, ON_CALL, REPLAY_RING, screen_time

AMBER = "ffbe62"
MINT = "83e7cc"
IVORY = "fff0c6"
BLACK = "050e1c"


def base():
    rect(-120, -210, 2080, 1310, lg(0, 100, 1286, 656, "674d46", "6c4532", "262438"))
    # Bevel and seam of a heavily used office phone.
    rect(21, 2, 1557, 959, BLACK, 0.87, 135, 14)
    rect(24, -12, 1551, 962, lg(134, 17, 1691, 400, "637884", "9d8563", "303c47", "59636b"), r=127)
    rect(25, -7, 1543, 936, lg(331, -21, 440, 956, "446070", "2d424e", "202e42", "152636"), r=122)
    outline(42, 10, 1509, 894, "9da9a0", 3, 0.45, 108)
    line(388, 5, 388, 872, "102739", 5, 0.7)
    line(392, 9, 392, 873, "9da9a0", 2, 0.27)
    for j in range(4):
        for i in range(17 - j):
            x = 413 + i * 22 + j * 11
            y = 47 + j * 15
            oval(x, y + 2, 5, 5, "94a4a2", 0.7)
            oval(x, y, 5.5, 5.5, "101927")
    north(940, 69, 24, "aec6bb")
    text("NORTHSTAR", 983, 83, 36, "b9d0c6", "sans", 690, tracking=4.8)
    rect(1350, 53, 126, 41, "97a29a", 0.65, 25)
    rect(1347, 47, 128, 44, "121e2e", 1, 25)
    # Sunken glass display with a sliver of reflected light at the rim.
    rect(436, 139, 1060, 471, "99ada5", 0.69, 34)
    rect(430, 130, 1063, 473, lg(431, 126, 1431, 565, "1c2a3b", "455b64", "304b5c", "0a1729"), r=36)
    rect(444, 143, 1037, 443, "0a1624", r=26)
    rect(464, 163, 995, 403, lg(500, 165, 1339, 446, "0b2433", "153844", "0a2633"), r=12)
    outline(463, 163, 997, 404, "3c565e", 3, 0.74, 14)
    glow(871, 292, 540, "44b5af", 0.12)
    line(494, 316, 1428, 316, "81a4a0", 2, 0.63)
    # Each key has a thermal-printed strip just under the display.
    for i in range(4):
        with group(450 + 266 * i, 665):
            rect(-8, 0, 228, 136, "0d1526", 0.76, 33, 8)
            rect(-6, -3, 227, 126, BLACK, r=26)
            rect(1, -2, 214, 117, lg(114, 4, 108, 120, "344c59", "122130"), r=22)
            rect(3, -7, 210, 99, lg(86, -5, 103, 91, "486270", "314557"), r=21)
            line(19, -4, 192, -4, "b0c1b9", 2.3, 0.55)
            if i == 0:
                for j in range(-1, 2):
                    rect(99 + j * 18, 35, 8, 29, "bcd4d2", 0.9, 3)
            elif i == 1:
                stroke("M85 49H127M112 33L128 49 112 65", "bcd4d2", 5)
            elif i == 2:
                ring(106, 46, 18, 18, "bcd4d2", 4, 0.86)
                line(87, 60, 125, 32, "bcd4d2", 5)
            else:
                for j in range(3):
                    oval(82 + j * 24, 46, 5, 5, "bcd4d2")
    rng = Random(210)
    for _ in range(202):
        x, y = rng.uniform(288, 1546), rng.uniform(6, 800)
        line(x, y, x + rng.uniform(1, 5), y + 1, "fcdfa0", rng.uniform(1, 3), rng.uniform(0.04, 0.21))

    # The receiver in the near foreground casts a long, soft shadow across the cradle.
    with layer(blur=3.1):
        d = "M36-31Q190-80 330-38Q374-22 374 67L368 201Q363 252 322 288Q309 328 312 407Q302 462 350 511Q394 570 389 657L370 822Q36 886-72 759L-60 579Q-56 505 3 455Q29 396 28 345Q19 274-33 213L-44 42Q-36 4 36-31Z"
        with group(46, 51):
            fill(d, BLACK, 0.81, 23)
        shape(d, lg(7, 410, 363, 418, "223747", "425c6e", "223748", "0e1c31", "0b1728"), "071422", 7)
        with clip(d):
            fill("M-95-58H397L332 147Q168 86-48 137Z", lg(4, 5, 199, 115, "54717a", "306176", "223b51"))
            stroke("M-63 113Q109 17 347 119Q244 336 323 584Q181 545-17 584", "8ebbc1", 7, 0.52)
            stroke("M14 94Q113 279 60 588M-43 623Q142 530 361 634", "0f2334", 6)
            stroke("M353 12Q373 48 363 169Q364 243 315 278", "e9b272", 7, 0.87)
            stroke("M309 309Q292 420 338 510Q385 589 367 675", "e7ac70", 6, 0.68)
            glow(77, 82, 213, "a4ccd3", 0.21)
    glow(1407, 22, 458, "ff9e47", 0.26)
    glow(356, 625, 293, "6de6dc", 0.10)


def second_line(t):
    # The two angles share one phone vibration. Count the overlap just once.
    elapsed = screen_time(EVAN_RING) - screen_time(NADIA_PICKUP)
    elapsed += screen_time(ON_CALL + t) - screen_time(ON_CALL + REPLAY_RING)
    minutes, seconds = divmod(int(elapsed), 60)
    u = ramp(t, 38.59, 40.80)
    # A double ring, a breath, then another double ring.
    ringing = sum(
        pulse(t, a - 0.02, a + 0.05, a + 0.21, a + 0.4) for a in (38.595, 39.07, 40.02, 40.495)
    )
    kick = bell(t, 38.68, 0.13)
    with camera(836 + 53 * u, 323 + 9 * u, 1.144 + 0.079 * u + 0.013 * kick, -4.25 + 1.63 * u):
        base()
        rect(1356, 55, 110, 27, "813e36", r=16)
        rect(1356, 55, 110, 27, AMBER, 0.31 + 0.67 * ringing, 16)
        line(1371, 61, 1440, 61, "fff5bb", 4, 0.32 + 0.56 * ringing)
        glow(1400, 66, 195, "ff8b2b", 0.27 + 0.61 * ringing, 138)
        # Nadia stays on line one. The incoming call never displaces hers.
        oval(531, 244, 14, 14, MINT)
        glow(531, 244, 48, MINT, 0.48)
        text("01", 578, 264, 56, MINT, "mono", 590)
        text("Nadia", 712, 263, 63, MINT, "sans", 595)
        text(f"{minutes:02d}:{seconds:02d}", 1386, 263, 53, MINT, "mono", 500, "right")
        with clip((464, 163, 995, 403)):
            rect(461, 318, 1003, 255, "ff922c", 0.055 + 0.11 * ringing)
            glow(601, 440, 342, "ff9829", 0.18 + 0.31 * ringing)
            with group(580, 440, 1.03 + 0.046 * ringing):
                ring(0, 0, 73, 73, AMBER, 4, 0.83)
                oval(0, 0, 63, 63, "be6227", 0.4 + 0.41 * ringing)
                handset_icon(0, 0, 6 * sin(78 * t) * ringing, 0.97)
            text("FAMILY LINE 02", 719, 404, 42, AMBER, "sans", 650, tracking=4.3)
            text("Incoming call", 712, 506, 99, IVORY, "sans", 600, tracking=-1.4)
            fill(f"M{741 + 85 * u} 162h146L513 569H384Z", "9eeae1", 0.036)
            for y in range(168, 564, 7):
                line(468, y, 1453, y, "bfecdd", 1, 0.037)
        glow(497, 435, 247, "ffa437", 0.11 + 0.18 * ringing)
    rect(0, 0, 1600, 800, lg(0, 0, 1600, 0, "06162a55", "00162900", "05132a00", "04112128"))
