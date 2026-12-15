"""The edit. The performance, music, and camera share a single 24 fps clock."""

from bisect import bisect_right
from math import ceil

from ink import FPS, finish, rect, smooth

from . import home, memory, outside, piano, recital, shift_change, winter
from .script import LENGTH


def repeat_key(t):
    piano.keys(t, True)


SHOTS = (
    (0.00, piano.keys),
    (1.91, home.kid_angle),
    (3.31, home.dad_angle),
    (5.50, home.kid_angle),
    (6.78, home.dad_angle),
    (8.40, piano.keys),
    (9.85, home.dad_angle),
    (11.34, home.pair),
    (13.00, memory.tuning),
    (15.20, piano.keys),
    (16.29, memory.computer_keys),
    (18.47, memory.bright_idea),
    (20.86, memory.screen),
    (23.54, memory.bright_idea),
    (26.06, memory.screen),
    (29.25, home.pair),
    (30.72, memory.invitation),
    (32.91, recital.recital),
    (35.17, recital.solo),
    (37.10, recital.front_row),
    (39.42, recital.solo),
    (40.69, repeat_key),
    (42.17, outside.gift),
    (43.57, outside.reunion),
    (45.34, outside.by_ramp),
    (47.47, outside.by_gym),
    (49.44, outside.threshold),
    (51.69, outside.by_ramp),
    (54.23, outside.by_ramp),
    (57.17, outside.by_gym),
    (60.14, outside.by_ramp),
    (61.86, outside.by_gym),
    (64.31, outside.by_ramp),
    (66.42, outside.kindness),
    (69.74, memory.screen),
    (72.49, winter.office),
    (74.89, outside.threshold),
    (76.27, recital.front_row),
    (78.15, recital.solo),
    (79.40, shift_change.evan_close),
    (81.04, shift_change.transfer),
    (82.82, shift_change.supervisor),
    (85.03, shift_change.transfer),
    (86.46, shift_change.evan_close),
    (89.89, shift_change.supervisor),
    (91.32, shift_change.transfer),
    (91.93, shift_change.evan_close),
    (93.25, shift_change.close),
)
TIMES = tuple(start for start, _ in SHOTS)
CUTS = tuple(ceil(t * FPS) for t in (*TIMES, LENGTH))


def frame(t):
    idx = max(0, bisect_right(TIMES, t) - 1)
    SHOTS[idx][1](t)
    finish(t, 0.102)
    if t < 0.233 or t > LENGTH - 0.71:
        rect(
            0,
            0,
            1600,
            800,
            "030815",
            1 - smooth(t, -0.021, 0.233) + smooth(t, LENGTH - 0.71, LENGTH - 0.063),
        )
