"""Shot boundaries in cue seconds. Sample the animation on every output frame."""

from functools import wraps
from itertools import pairwise
from math import sin

import shift
import workstation
from desk import desk
from dialogue import film_clock, voice
from incident import initial_result, preview, shelter_search, yesterday
from ink import (
    H,
    W,
    anim,
    bell,
    blink,
    camera,
    fill,
    finish,
    glow,
    group,
    layer,
    lg,
    north,
    oval,
    pulse,
    ramp,
    rect,
    setpiece,
    smooth,
    text,
)
from keystroke import almost, pressed
from memory import close, flood
from oncall import engineer
from people import adult, sami
from rain import monitor, office, waiting_room
from shoes import shoes
from sketchbook import sketchbook
from street import street
from switchboard import second_line
from timing import END, EVAN_RING, ON_CALL, cue_time, screen_time


def headlights(t):
    return anim(
        t,
        (0, 0),
        (54.85, 0.02),
        (57.2, 0.17),
        (60.4, 0.43),
        (63.8, 1),
        (65.5, 0.65),
        (68.8, 0.88),
        (73, 0.54),
        (78, 0.23),
    )


def mother(t):
    light = headlights(t)
    look_x = anim(
        t,
        (5, 0.79),
        (7.31, 0.83),
        (7.52, 0.16),
        (8.67, 0.13),
        (8.96, -0.66),
        (9.51, -0.71),
        (9.79, -0.59),
        (10.19, -0.86),
        (10.58, -0.12),
        (10.78, 0.28),
        (11.19, 0.47),
        (15.15, 0.55),
        (16.4, 0.32),
        (17.42, 0.41),
        (18.38, 0.91),
        (19.26, 0.71),
        (31.03, 0.89),
        (32.91, 0.74),
        (33.16, 0.38),
        (34.37, 0.18),
        (35.38, 0.11),
        (35.49, 0.66),
        (36.25, 0.59),
        (37.23, 0.92),
        (49.92, 0.08),
        (50.38, 0.58),
        (51.1, 0.86),
        (51.8, 0.6),
        (55.12, 0.28),
        (56.15, 0.39),
        (56.57, 0.88),
        (58.12, 0.73),
        (58.87, 0.95),
        (61.46, 0.58),
        (61.85, -0.71),
        (63.04, -0.57),
        (65.65, -0.64),
        (66.16, 0.02),
        (67, 0.17),
        (67.88, 0.18),
        (70.17, 0.09),
        (70.47, 0.64),
        (71.14, 0.61),
        (71.24, 0.44),
        (71.84, 0.48),
        (72.04, 0.87),
        (72.54, 0.79),
        (76, 0.76),
        (81, 0.1),
        (83.6, -0.48),
        (86.6, -0.58),
        (88.1, 0.08),
    )
    look_y = anim(
        t,
        (5, 0.34),
        (7.22, 0.21),
        (7.58, 1.18),
        (8.23, 0.93),
        (8.66, 0.84),
        (8.87, 1.24),
        (10.08, 1.23),
        (10.43, 0.78),
        (10.78, -0.08),
        (11.21, -0.29),
        (15, 0.12),
        (16.34, -0.31),
        (17.14, -0.42),
        (17.83, -0.06),
        (18.4, 0.25),
        (20.16, 1),
        (31.18, 0.14),
        (33.15, 0.86),
        (35, 0.78),
        (35.66, 0.03),
        (37.7, 0.32),
        (49.9, 0.51),
        (50.38, -0.51),
        (51.16, -0.29),
        (52, 0.26),
        (55.17, 0.79),
        (56.23, 0.16),
        (57.04, -0.55),
        (58.15, -0.57),
        (59.01, -0.17),
        (63.51, -0.71),
        (67.68, 1.24),
        (70.17, 1.25),
        (70.55, -0.35),
        (71.28, -0.4),
        (72.3, -0.3),
        (72.72, 0.38),
        (76, 0.78),
        (83, -0.17),
        (86.71, -0.07),
        (88.32, 1.02),
    )
    tilt = anim(
        t,
        (5.94, 3),
        (6.86, 5),
        (7.44, 5),
        (8.37, 14),
        (9.3, 15),
        (9.91, 12),
        (10.38, 3),
        (10.79, -4),
        (11.36, -1),
        (15.11, 4),
        (16.98, -3),
        (17.74, -1),
        (19.6, 7),
        (30.8, 1),
        (31.97, 2),
        (34.81, 8),
        (35.87, 6),
        (36.7, 2),
        (37.82, -1),
        (50, 7),
        (50.85, -4),
        (51.96, -2),
        (55.11, 7),
        (56.25, 4),
        (58.11, -6),
        (59.33, -4),
        (61.67, -3),
        (62.45, -9),
        (64.11, -5),
        (65.78, -7),
        (67.11, 12),
        (68.91, 15),
        (70.09, 13),
        (71.49, 0),
        (72.88, -3),
        (75.06, 6),
        (81.12, 5),
        (84.6, -1),
        (86.34, -3),
        (88.53, 7),
    )
    bl = blink(
        t,
        6.12,
        7.53,
        8.81,
        10.59,
        15.73,
        17.83,
        18.11,
        32.86,
        35.13,
        37.21,
        50.13,
        51.8,
        55.69,
        58.55,
        67.55,
        70.32,
        72.59,
        85.38,
        87.62,
    )
    worry = anim(
        t,
        (6, 0.65),
        (8.5, 0.97),
        (14, 0.45),
        (17.19, 0.87),
        (19.44, 0.97),
        (31, 0.67),
        (33.3, 0.81),
        (35.5, 0.31),
        (37.82, 0.94),
        (50.01, 0.8),
        (50.71, 0.46),
        (52, 0.56),
        (55.16, 0.96),
        (57.1, 0.48),
        (58.8, 0.66),
        (67.9, 0.79),
        (69.34, 0.91),
        (70.66, 0.71),
        (72.72, 1.12),
    )
    # Eyes lead the head. The body moves later, pivoting from her seat.
    lean = anim(
        t,
        (5.91, 0.04),
        (7.06, 0.51),
        (8.35, 0.77),
        (9.83, 0.91),
        (10.68, -0.42),
        (11.31, -0.18),
        (15.26, 0.08),
        (16.52, 0.23),
        (18.21, 0.16),
        (19.63, 0.85),
        (31, 0.24),
        (32.05, 0.03),
        (34.01, 0.48),
        (35.65, 0.29),
        (37.71, 0.72),
        (49.90, 0.59),
        (50.83, -0.43),
        (51.73, -0.26),
        (55.12, 0.58),
        (56.78, -0.12),
        (58.37, -0.33),
        (59.23, 0.04),
        (62.61, -0.55),
        (65.45, -0.21),
        (67.85, 0.92),
        (69.92, 0.76),
        (70.51, 0.68),
        (71.18, -0.14),
        (72.4, 0.12),
        (75.85, 0.67),
        (84, 0.22),
        (88.91, 0.67),
    )
    turning = anim(
        t,
        (6, 0.41),
        (7.14, 0.49),
        (8.31, 0.13),
        (9.27, -0.46),
        (10.09, -0.53),
        (10.95, 0.25),
        (15.44, 0.06),
        (16.98, 0.35),
        (18, 0.29),
        (19.57, -0.22),
        (31, 0),
        (33.6, -0.33),
        (34.96, -0.2),
        (36.04, 0.38),
        (37.9, 0.45),
        (49.93, -0.15),
        (50.76, 0.44),
        (51.83, 0.35),
        (55.22, -0.22),
        (57.31, 0.06),
        (59, 0.5),
        (62.6, -0.78),
        (65.86, -0.68),
        (67.7, 0.17),
        (70.08, -0.12),
        (70.95, 0.12),
        (72.7, 0.44),
        (81, 0.36),
        (84, -0.41),
        (87.35, -0.45),
        (88.5, 0.04),
    )
    energy = (
        bell(t, 16.13, 0.26)
        + bell(t, 31.71, 0.27)
        + bell(t, 35.63, 0.28)
        + bell(t, 57.04, 0.34)
        + bell(t, 70.81, 0.29)
    )
    # Let her shoulders fall after the answer. The neck takes less of the movement.
    intake = (
        bell(t, 15.69, 0.35)
        + bell(t, 31.34, 0.45)
        + bell(t, 50.36, 0.38)
        + bell(t, 55.66, 0.39)
        + bell(t, 70.33, 0.3)
    )
    drop = (
        pulse(t, 18.11, 19.43, 24.7, 29.1)
        + pulse(t, 33.36, 34.47, 34.9, 35.29)
        + pulse(t, 58.31, 59.3, 61.43, 62.8)
    )
    with group(
        114 + 4 * lean, 913 + 6 * lean + 9 * drop - 6 * intake, 1, angle=1.76 * lean, pivot=(114, 913)
    ):
        adult(
            t,
            False,
            *voice("nad", t),
            bl,
            (look_x, look_y),
            worry,
            0.36 + 0.63 * light,
            tilt + 1.26 * energy,
            turning,
        )


def son(t):
    tilt = anim(
        t,
        (0, 8),
        (2.66, 1),
        (3.99, -12),
        (5.49, -15),
        (6.21, -13),
        (14.9, -4),
        (16.6, -14),
        (18.13, -13),
        (19.4, 2),
        (34.6, 4),
        (36.6, -9),
        (37.98, -11),
        (61.73, 6),
        (62.7, -15),
        (65.64, -14),
        (67.28, -9),
        (72.01, -3),
        (73.66, -10),
        (74.22, -17),
        (75.26, -14),
        (75.87, -9),
    )
    x = anim(
        t,
        (2, 0.1),
        (2.94, 0.67),
        (3.43, 0.8),
        (4.88, 0.72),
        (5.21, 0.93),
        (6.18, 0.93),
        (15.22, 0.12),
        (15.8, 0.84),
        (18.68, 0.61),
        (19.07, -0.03),
        (35.02, 0.12),
        (35.4, 0.87),
        (37.9, 0.46),
        (61.71, 0.28),
        (61.88, 0.98),
        (65.07, 0.93),
        (65.26, 0.51),
        (67.42, 0.64),
        (72.58, 0.12),
        (73, 0.77),
        (74.4, 0.91),
        (75, 0.81),
        (75.59, 0.18),
    )
    y = anim(
        t,
        (2, 0.8),
        (3.7, -0.95),
        (4.4, -0.85),
        (5.51, -0.81),
        (6.2, -0.92),
        (15.11, 0.34),
        (15.68, -0.81),
        (18.71, -0.91),
        (19.12, 0.72),
        (34.9, 0.9),
        (35.71, -0.96),
        (37.74, -0.85),
        (61.66, 0.7),
        (61.94, -0.32),
        (64.84, -0.34),
        (65.33, -0.81),
        (67.72, -0.73),
        (72.45, 0.38),
        (73.1, -0.92),
        (74.8, -0.87),
        (75.61, 0.68),
    )
    b = blink(t, 3.66, 5.08, 16.12, 18.92, 35.47, 37.8, 62.28, 65.37, 67.04, 73.01, 74.84)
    worry = anim(
        t,
        (2, 0.45),
        (4.91, 0.76),
        (5.8, 0.89),
        (16, 0.44),
        (18.9, 0.78),
        (35, 0.49),
        (37.11, 0.85),
        (72.4, 0.85),
        (74.16, 0.12),
        (75.47, 0.41),
    )
    sami(
        t,
        *voice("sam", t),
        b,
        (x, y),
        worry,
        0.35 + 0.52 * headlights(t),
        tilt,
        x * 0.72 - 0.2,
    )


def shelter_light(t):
    glow(1483, 39, 573, "ffb355", 0.36 + 0.15 * sin(t * 0.73))
    glow(69, 793, 390, "428295", 0.21)
    light = headlights(t)
    if light:
        x = 1690 - 1260 * light
        glow(x, 419, 538, "ffb254", light * 0.31)
        glow(x, 422, 881, "ffcf78", light * 0.23, 76)
    rect(0, 676, 1600, 200, lg(0, 671, 0, 829, "05132400", "100e24a1"))


def boy_close(t):
    last = t > 70
    u = ramp(t, 72.64, 75.49) if last else ramp(t, 2.91, 6.06)
    with camera(831 - 36 * u, 392, 1.12):
        waiting_room(t, headlights(t))
    size = (1.39 + 0.18 * u) if last else 1.19 + 0.16 * u
    with group(1229 - 81 * last + 30 * u, 98 - 49 * u - 40 * last, -size, sy=size):
        son(t)
    # Mother's shoulder, just out of focus.
    with group(-110 + 53 * u - 94 * last, 0):
        setpiece(shoulder)
    shelter_light(t)


def shoulder():
    with layer(blur=16):
        fill(
            "M0-19L271-36L315 63L281 263L123 383L308 455L467 871H-48Z",
            lg(67, 259, 281, 558, "632c35", "261c2f", "1c384c", "092034"),
        )
        oval(266, 637, 174, 173, "6a344a")
        oval(399, 544, 68, 68, "cc7e76")
        glow(355, 530, 149, "ffb96b", 0.39)


def together(t):
    first = t < 22
    u = ramp(t, 15.2, 19.54) if first else ramp(t, 34.91, 37.98)
    with camera(794 + 40 * u, 395 + 16 * u, 1.12 + 0.03 * u):
        waiting_room(t, headlights(t))
    with camera(806 + 47 * u, 394 + 20 * u, 1.045 + 0.063 * u):
        with group(263, 54, 0.95):
            mother(t)
        with group(1328, 263, -0.89, sy=0.89):
            son(t)
    shelter_light(t)


def woman_close(t):
    if t < 10:
        u = ramp(t, 6.02, 8.65)
        # Close enough to see the baby sleeping against the mother.
        x, y, s = 378 - 76 * u, 67 - 9 * u, 0.96 + 0.05 * u
    elif t < 40:
        u = ramp(t, 31.02, 35.04)
        x, y, s = 201 - 57 * u, -69 - 65 * u, 1.57 + 0.20 * u
    elif t < 53:
        u = ramp(t, 50.04, 52.07)
        x, y, s = 295 + 23 * u, 99 - 20 * u, 1.04 + 0.09 * u
    elif t < 67:
        u = ramp(t, 55.21, 59.29)
        x, y, s = 212 + 12 * u, 54 - 118 * u, 1.17 + 0.33 * u
    else:
        u = ramp(t, 69.91, 72.73)
        x, y, s = 350 - 45 * u, -134 - 81 * u, 1.77 + 0.26 * u
    with camera(771 + 36 * u, 415 - 6 * u, 1.17):
        waiting_room(t, headlights(t))
    with group(x, y, s):
        mother(t)
    if t < 10:
        with group(1611 + 84 * u, 351, -0.82, sy=0.82):
            son(t)
    shelter_light(t)


def sleeping(t):
    u = ramp(t, 67.4, 69.89)
    with camera(818, 414, 1.16):
        waiting_room(t, headlights(t))
    s = 2.21 + 0.26 * u
    with group(789 - 355 * s + 69 * u, 329 - 618 * s - 20 * u, s):
        mother(t)
    shelter_light(t)
    glow(1178, 193, 496, "ffb656", 0.33)


def maya(t):
    anxious = anim(
        t,
        (11, 0.48),
        (13, 0.31),
        (15.52, 0.57),
        (28.11, 0.97),
        (31.08, 0.7),
        (37.83, 0.94),
        (40.13, 1.07),
        (42.2, 0.81),
        (42.73, 0.37),
        (44.9, 0.21),
        (58.93, 0.79),
        (60.86, 1.08),
        (78.46, 0.81),
        (81.25, 0.58),
        (82.4, 0.91),
        (84.29, 0.99),
    )
    eyes_x = anim(
        t,
        (11.1, 1),
        (12.25, 0.81),
        (13.1, 0.47),
        (13.42, 0.15),
        (14.9, 0.18),
        (15.2, 0.7),
        (28, 0.9),
        (29.16, 0.71),
        (29.45, -0.13),
        (30.7, -0.24),
        (31.15, 0.17),
        (37.82, -0.02),
        (39.98, 0.56),
        (40.56, 0.77),
        (41.89, 0.63),
        (42.17, 0.38),
        (42.42, 1.24),
        (43.33, 0.78),
        (43.7, 1.04),
        (44.36, 0.57),
        (44.91, 0.28),
        (59.18, 1),
        (60.07, 0.88),
        (60.43, 0.31),
        (61.44, 0.45),
        (78.31, 1),
        (79.61, 0.82),
        (80.22, 0.58),
        (80.43, -0.44),
        (81.83, -0.68),
        (82.1, -0.5),
        (83.12, -0.45),
        (84.3, -0.38),
    )
    eyes_y = anim(
        t,
        (11.08, 0.49),
        (12.15, 0.41),
        (13.67, 0.14),
        (15.31, 0.31),
        (28.08, 0.22),
        (28.67, 0.47),
        (29.85, 1.18),
        (30.97, 0.92),
        (37.67, 0.74),
        (38.82, 1),
        (39.33, 0.3),
        (40.65, 0.74),
        (41.73, 0.81),
        (42.08, 1.02),
        (42.47, -0.58),
        (43.08, -0.42),
        (43.46, -0.08),
        (44.87, 0.39),
        (59.01, 0.37),
        (60.32, 0.92),
        (61.55, 0.85),
        (78.18, 0.59),
        (80.05, 0.51),
        (80.54, -0.55),
        (81.5, -0.41),
        (84.2, -0.39),
    )
    tilt = anim(
        t,
        (11.06, 5),
        (12.18, 0.7),
        (14.1, -3),
        (15.5, 1),
        (28.01, 2),
        (29.92, 10),
        (31.21, 7),
        (38, 9),
        (38.7, 12),
        (39.65, 4),
        (40.37, 5),
        (42.02, 8),
        (42.85, -4),
        (43.46, -5),
        (44.96, 1),
        (59.1, -2),
        (60.3, 4),
        (61.68, 8),
        (78.2, 6),
        (79.47, 6),
        (80.19, 4),
        (80.96, -5),
        (83.91, -3),
    )
    bl = blink(
        t,
        12.49,
        14.83,
        28.43,
        29.63,
        30.91,
        38.53,
        39.43,
        41.67,
        42.36,
        43.82,
        59.89,
        60.77,
        79.74,
        80.38,
        82.33,
    )
    turn = anim(
        t,
        (11, 0.48),
        (14.9, -0.06),
        (28.8, 0.45),
        (29.42, -0.6),
        (30.85, -0.38),
        (38.01, -0.24),
        (39.88, 0.38),
        (42, -0.19),
        (42.76, 0.69),
        (45, 0.19),
        (59.13, 0.55),
        (61.31, 0.2),
        (78.66, 0.45),
        (80.21, 0.41),
        (81.11, -1),
        (84.05, -0.95),
    )
    light = anim(
        t,
        (11, 0.35),
        (28, 0.31),
        (38, 0.26),
        (42.17, 0.21),
        (42.42, 1.0),
        (42.86, 0.87),
        (44.89, 0.66),
        (59.26, 0.39),
        (61, 0.28),
        (78.27, 0.55),
        (80.87, 0.28),
    )
    adult(
        t,
        True,
        *voice("may", t),
        bl,
        (eyes_x, eyes_y),
        anxious,
        light,
        tilt,
        turn,
    )


def desk_side(t):
    if t < 16:
        u = ramp(t, 11.23, 15.45)
        sx = 1.03 + 0.07 * u
        x = 1294 - 65 * u
        y = 105 - 26 * u
        near = 51 + 41 * u
    elif t < 35:
        u = ramp(t, 28.08, 31.12)
        sx = 1.41 + 0.09 * u
        x = 1254 + 24 * u
        y = 7 - 19 * u
        near = -107 - 43 * u
    elif t < 45:
        u = ramp(t, 37.87, 44.94)
        aware = smooth(t, 42.17, 44.12)
        sx = 1.04 + 0.29 * u + 0.12 * aware
        x = 1249 + 8 * u + 81 * aware
        y = 82 - 73 * u - 34 * aware
        near = 31 - 79 * u - 43 * aware
    elif t < 65:
        u = ramp(t, 59.18, 61.61)
        sx = 1.68 + 0.18 * u
        x = 1420 + 43 * u
        y = -110 - 58 * u
        near = -214 - 53 * u
    else:
        u = ramp(t, 78.39, 83.96)
        sx = 1.17 + 0.39 * u
        x = 1378 - 111 * u
        y = 68 - 154 * u
        near = 44 - 260 * u
    with camera(801 - 53 * u, 413, 1.14 + 0.03 * u):
        office(t)
    with group(x, y, -sx, sy=sx):
        maya(t)
    monitor(near)
    chime = anim(t, (42.14, 0), (42.4, 1), (43, 0.83), (45, 0.51), (46, 0))
    glow(449, 557, 731, "62d9e4", 0.11 + 0.26 * chime)
    glow(1206, 62, 433, "ff8d51", 0.28)
    rect(0, 710, 1600, 100, lg(0, 706, 0, 812, "15182900", "03132880"))


def speak_to_engineer(t):
    # She looks back down at the unsent draft, then away to ask for help.
    read = pulse(t, 87.35, 87.94, 89.06, 89.94)
    flinch = smooth(t, 94.21, 94.36)
    tilt = anim(
        t,
        (86.37, -6),
        (87.37, -3),
        (88.05, 6),
        (88.94, 10),
        (89.61, 2),
        (90.48, -5.6),
        (91.2, -1),
        (92.22, -4.5),
        (92.79, 0),
        (93.5, -4),
        (94.27, -6.5),
    )
    gaze = anim(
        t,
        (86.38, 0.15),
        (87.12, 0.22),
        (87.29, 0.9),
        (88.4, 0.76),
        (88.59, 0.48),
        (89.32, 0.69),
        (89.46, 0.03),
        (90.7, 0.06),
        (90.85, -0.33),
        (91.53, -0.31),
        (91.73, 0.36),
        (92.39, 0.31),
        (92.7, -0.69),
        (94.18, -0.72),
        (94.33, 0.88),
    )
    worry = anim(
        t,
        (86.42, 0.62),
        (87.51, 0.72),
        (88.5, 1.12),
        (89.14, 1),
        (89.97, 0.64),
        (91.22, 0.89),
        (92.11, 0.78),
        (93.57, 1),
        (94.34, 1.07),
    )
    turn = anim(
        t,
        (86.42, -0.34),
        (87.66, 0.02),
        (88.42, 0.71),
        (89.11, 0.64),
        (90.64, -0.48),
        (91.92, 0.28),
        (92.59, 0.21),
        (93.3, -0.45),
        (94.29, -0.64),
    )
    eyes = (gaze, 0.12 + 0.85 * read - 0.31 * smooth(t, 89.1, 89.57) + 0.83 * flinch)
    light = 0.47 + 0.45 * read - 0.24 * smooth(t, 89.54, 90.73)
    adult(
        t,
        True,
        *voice("may", t),
        blink(t, 87.46, 89.21, 92.48),
        eyes,
        worry,
        light,
        tilt + flinch * 3,
        turn,
    )


def private_call(t):
    # Framed through a gap in the cubicles. The call is for the engineer alone.
    u = ramp(t, 86.38, 89.69)
    lean = pulse(t, 87.34, 88.31, 88.97, 89.82)
    with camera(881 - 46 * u, 412, 1.18 + 0.05 * u, -0.51):
        office(t, 0.23)
    size = 0.98 + 0.106 * u + 0.034 * lean
    with group(1109 - 42 * u - 23 * lean, 115 - 45 * u + 23 * lean, -size, sy=size):
        speak_to_engineer(t)
    monitor(133 - 137 * u)
    with group(1721 + 172 * u, 59, -1.14, sy=1.17):
        monitor()
    glow(338, 601, 742, "5ad9dd", 0.20 + 0.06 * lean)
    glow(1205, 74, 391, "ff9a55", 0.34)
    rect(0, 662, 1600, 144, lg(0, 665, 0, 805, "06122600", "041226b2"))


def appeal(t):
    # Hold on her face for the question. The next ring gets to her first.
    u = ramp(t, 89.64, 94.38)
    with camera(805 + 61 * u, 398, 1.61 + 0.26 * u, 0.51 - 0.64 * u):
        office(t, 0.19)
    size = 1.73 + 0.36 * u
    with group(1393 - 45 * u, -128 - 114 * u, -size, sy=size):
        speak_to_engineer(t)
    monitor(-207 - 201 * u)
    glow(162, 563, 714, "5fc6d5", 0.19 - 0.084 * u)
    glow(1348, 28, 528, "ff9447", 0.26)
    glow(369, 679, 575, "ff903c", 0.41 * smooth(t, 94.21, 94.34))
    rect(0, 674, 1600, 140, lg(0, 681, 0, 813, "17152b00", "04102269"))


def answer_call(t):
    u = smooth(t, 9.73, 11.35)
    with camera(765 + u * 25, 427 - u * 9, 1.25):
        waiting_room(t, 0)
    with group(607 - 36 * u, -30 + 74 * u, 1.02 + 0.14 * u):
        mother(t)
    shelter_light(t)


def platform(t):
    if t < 15:
        u = ramp(t, 8.51, 11.37)
        with camera(878 + 84 * u, 409 + 16 * u, 1.13 + 0.164 * u):
            street(t, cast=(mother, son))
    else:
        u = ramp(t, 61.58, 67.55)
        with camera(810 + 103 * u, 401 - 13 * u, 1.035 + 0.25 * u):
            street(t, True, cast=(mother, son))


def kitchen(t):
    u = ramp(t, 19.39, 24.86)
    with camera(843 - 43 * u, 338 + 62 * u, 1.23 - 0.214 * u, 0.36 * (1 - u)):
        flood(t)


def credits(t, poster=False):
    u = ramp(t, 83.86, 89.5)
    with camera(833 - 24 * u, 403 + 6 * u, 1.09 - 0.061 * u):
        street(t, True, poster, cast=(mother, son))
    if not poster:
        k = smooth(t, 83.96, 85.3)
        rect(
            0,
            0,
            1600,
            800,
            lg(
                0,
                300,
                1020,
                300,
                "04111ffb",
                "091622ea",
                "09192aaf",
                "0a182700",
                stops=[0, 0.34, 0.69, 0.99],
            ),
            k,
        )
        with group(0, 16 * (1 - k)):
            text("The Last", 116, 349, 142, "fff1c9", "display", 500, tracking=-3.2, a=k)
            text("Bus", 112, 526, 223, "fff1c9", "display", 450, tracking=-6, a=smooth(t, 84.52, 85.83))
            a = smooth(t, 84.98, 86.42)
            glow(534, 456, 113, "ff984f", 0.45 * a)
            with layer(a), group(534, 462, angle=7):
                north(0, 0, 36, "ffc778")
    rect(0, 0, W, H, "06101b", smooth(t, 88.14, 89.31))


def opening(t):
    with group(1600, 0, -1, sy=1):
        shoes(t)


def shoes_still(t):
    with group(1600, 0, -1, sy=1):
        shoes(t - 75, True)


def regret(t):
    # Nadia’s voicemail cuts through. The red pulse on the screen dies away.
    u = ramp(t, 4.66, 7.56)
    with camera(859 - 71 * u, 397, 1.35 + 0.15 * u):
        office(t, 0.29)
    size = 1.44 + 0.19 * u
    with group(1389 - 135 * u, -28 - 59 * u, -size, sy=size):
        adult(
            t,
            True,
            0,
            0,
            blink(t, 5.04, 6.74),
            (0.45 + 0.1 * u, 0.19 + 0.77 * u),
            0.62 + 0.52 * u,
            0.56 - 0.41 * u,
            1 + 10 * smooth(t, 5.01, 7.31),
            0.18 + 0.43 * u,
        )
    monitor(-157 - 144 * u)
    glow(220, 591, 624, "53ccd5", 0.27 - 0.13 * u)
    glow(1284, 58, 403, "ff9046", 0.37)
    rect(0, 0, 1600, 810, lg(0, 0, 0, 734, "170d1b00", "050c1d4e"))
    rect(0, 0, 1600, 800, "061323", 0.24 * smooth(t, 6.9, 7.43))


def pier(t):
    u = ramp(t, 7.4, 8.91)
    with camera(783 + 71 * u, 382 + 33 * u, 1.106 + 0.111 * u, -0.5 + 0.5 * u):
        street(7.25 + u * 1.2, cast=(mother, son))
    rect(0, 0, 840, 800, lg(0, 390, 840, 390, "071422d5", "07142200"))
    text("TONIGHT", 118, 429, 56, "ffdea2", "sans", 635, tracking=8.1)


def guide_intro(t):
    # The separate course-author guide has its own opening and voice performance.
    u = 31 + t
    with film_clock(u, guide=True):
        if u < 34.94:
            woman_close(u)
        else:
            together(u)
    finish(u, 0.102)


def retime(draw, start, end, a, b):
    """Run a performance between two pose keys. The dialogue stays at its recorded speed."""

    @wraps(draw)
    def wrapped(t):
        draw(a + (b - a) * (t - start) / (end - start))

    return wrapped


def edit(entries, start, stop):
    sequence = []
    for (at, draw, *pose_keys), (end, *_) in pairwise([*entries, (stop - start,)]):
        assert end > at
        if pose_keys:
            a, b = pose_keys
        else:
            a, b = at, end
        sequence.append((start + at, retime(draw, start + at, start + end, a, b)))
    return sequence


def family_reel():
    return edit(
        [
            (0, initial_result),
            (1.69, pressed),
            (2.38, yesterday),
            (4.72, regret),
            (7.46, pier),
            (8.98, opening, 0.16, 2.4),
            (9.91, boy_close, 3.39, 5.82),
            (11.15, woman_close, 6.23, 8.74),
            (12.51, answer_call, 9.76, 11.29),
            (13.92, desk_side, 11.37, 15.23),
            (15.99, together, 15.36, 18.69),
            (17.92, kitchen, 19.51, 24.73),
            (20.62, close, 24.81, 28.08),
            (22.72, woman_close, 31.31, 34.6),
            (24.49, desk_side, 42.08, 44.59),
            (26.16, shelter_search),
            (29.45, desk, 44.93, 50.01),
            (32.74, woman_close, 50.06, 51.97),
            (33.97, desk, 52.00, 55.22),
            (36.74, woman_close, 55.34, 59.03),
            (38.67, desk_side, 59.17, 61.47),
            (39.69, platform, 61.64, 66.14),
            (42.31, sleeping, 67.46, 69.89),
            (43.97, woman_close, 69.96, 72.72),
            (46.00, preview, 72.56, 76.38),
            (49.29, almost, 76.33, 77.98),
            (50.40, boy_close, 72.74, 75.46),
            (51.71, shoes_still, 75.49, 78.36),
            (EVAN_RING, engineer, 83.33, 85.92),
            (55.65, private_call, 86.51, 89.58),
            (57.70, appeal, 89.7, 92.35),
            (59.18, credits, 84.02, 89.39),
        ],
        0,
        ON_CALL,
    )


def engineer_reel():
    # Rewind through the same call. Keep the lift of his pencil, the phone
    # pickup and the cut to his fingertip in sync with the sound edit.
    return edit(
        [
            (0, shift.exterior),
            (2.68, sketchbook),
            (3.67, shift.what_broke),
            (5.72, shift.reverse),
            (9.47, shift.grin),
            (11.89, engineer, 83.46, 85.88),
            (13.22, shift.greeting),
            (14.07, private_call, 86.93, 89.57),
            (15.39, shift.listening),
            (19.07, desk_side, 37.94, 40.29),
            (20.73, shift.order),
            (21.62, workstation.reach),
            (22.55, workstation.case_arrives),
            (25.14, shift.clue),
            (27.29, shift.question),
            (30.56, shift.floor),
            (33.42, shift.reverse),
            (36.04, workstation.take_case),
            (37.61, appeal, 92.53, 94.34),
            (38.59, second_line),
            (39.81, shift.promise),
            (41.72, together, 85.16, 88.59),
            (43.34, desk_side, 78.46, 83.87),
            (45.14, workstation.handoff),
        ],
        ON_CALL,
        END,
    )


SHOTS = [(screen_time(at), draw) for at, draw in family_reel() + engineer_reel()]


def frame(t):
    i = max(j for j, (a, _) in enumerate(SHOTS) if t >= a)
    start, fn = SHOTS[i]
    pose = cue_time(t)
    with film_clock(t):
        # Let the kitchen emerge through the rain for a few frames.
        if fn.__name__ == "kitchen" and t - start < 0.28:
            SHOTS[i - 1][1](pose)
            with layer(smooth(t, start, start + 0.28)):
                fn(pose)
        else:
            fn(pose)
    if t < 0.11:
        rect(0, 0, W, H, "04111b", 1 - smooth(t, -0.04, 0.11))
    finish(t, 0.102)
