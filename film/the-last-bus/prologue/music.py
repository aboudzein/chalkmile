"""Concert notes are shared with the animation. One note becomes a different chord."""

from math import pi

import numpy as np

from mix import SR, band, clock, curve, felt, hall, hz, put, soft, string, timeline, trim

from .script import LENGTH

# time, pitch, when the key is released, strength. A little boy's right hand:
# thumb on C, index on D, third finger on E. The index slips onto the black key.
PRACTICE = [
    (0.21, 60, 0.62, 1.04),
    (0.65, 62, 1.04, 0.88),
    (1.05, 64, 1.44, 1.14),
    (1.48, 63, 1.86, 1.28),
    (8.99, 63, 9.76, 1.0),
]
CONCERT = [
    (33.11, 67, 33.58, 0.87),
    (33.61, 64, 33.91, 0.99),
    (34.04, 62, 34.41, 0.80),
    (34.44, 60, 35.24, 1.04),
    (35.52, 57, 36.20, 0.96),
    (36.36, 60, 36.86, 0.88),
    (36.93, 62, 37.33, 0.72),
    (37.54, 64, 38.02, 0.91),
    (38.23, 60, 38.68, 0.80),
    (38.79, 62, 39.12, 0.77),
    (39.24, 64, 39.68, 0.96),
    (39.75, 63, 40.21, 1.24),
    (40.98, 63, 41.74, 0.96),
]
CLOSING = [(93.14, 63, 93.48, 0.84), (93.77, 63, 95.54, 1.07)]
FRAMES = round(SR * LENGTH)


def stereo():
    return np.zeros((FRAMES, 2), np.float32)


def piano(y, at, key, level, release=2.6, pan=None, visible=False):
    pitch = hz(key)
    # Slightly detuned unisons in the upright. The felt damper does not
    # cut the whole resonating case off when Evan lets go of a key.
    note = felt(key, level * 1.51, min(5.4, release + 2.35))
    t = timeline(len(note))
    decay = np.maximum(0, t - release)
    note *= 0.13 + 0.87 * np.exp(-decay * 7.4)
    if visible:
        for partial, gain in [(1, 0.016), (2, 0.014), (3, 0.007), (4, 0.008), (7, 0.0027), (9, 0.0012)]:
            f = partial * pitch * (1 + partial**2 * 0.000058)
            note += (
                level
                * gain
                * np.sin(2 * pi * t * f)
                * soft(t, 0, 0.004)
                * np.exp(-t * (0.87 + 0.36 * partial) - decay * 13)
            )
        for offset, volume, tone in [(0, 0.005, 223), (0.023, 0.002, 600), (release, 0.0021, 184)]:
            u = clock(0.11)
            hit = (0.27 * np.sin(u * tone * 2 * pi) + band(len(u), 107, 1242)) * np.exp(-u * 43)
            put(y, at + offset, trim(hit, 0.002, 0.038), -0.22, volume)
    put(y, at, note, pan if pan is not None else np.clip((key - 58) * 0.016, -0.37, 0.35))


def chord(y, at, notes, level, d=3.5):
    for i, key in enumerate(notes):
        piano(y, at + i * 0.014, key, level * (1 - 0.063 * i), d)


def strings(y, at, d, notes, level):
    for i, key in enumerate(notes):
        pan = (-0.42, 0.52, -0.22, 0.27, -0.08)[i]
        put(y, at + 0.061 * i, string(key, d, level * (1 - 0.105 * i), pan, key < 49), pan)


def bass(y, at, key, level):
    t = clock(1.91)
    f = hz(key)
    p = 2 * pi * f * t * (1 + 0.018 * np.exp(-t * 17))
    tone = sum(
        g * np.sin(p * i) * np.exp(-t * (1.65 + i * 0.57))
        for i, g in enumerate((1, 0.58, 0.31, 0.13, 0.09, 0.04, 0.02), 1)
    )
    tone += band(len(t), 460, 1354) * 0.075 * np.exp(-t * 33)
    put(y, at, trim(tone, 0.014, 0.15), -0.16, level * 0.043)


def brushes(y, start, beat, n):
    for i in range(n):
        t = clock(0.64)
        a = 0.43 + 0.57 * (i % 2)
        between = band(len(t), 1160, 5480) * np.exp(-4.6 * t)
        between += 0.36 * band(len(t), 490, 1800) * np.exp(-6 * t)
        put(y, start + i * beat, trim(between, 0.062 if i % 2 == 0 else 0.025, 0.27), 0.34, 0.0053 * a)
        if i % 2:
            u = clock(0.23)
            put(
                y,
                start + i * beat + beat * 0.64,
                trim(band(len(u), 4150, 9700) * np.exp(-24 * u), 0.002, 0.049),
                0.26,
                0.0042,
            )


def music():
    room = stereo()
    for at, key, end, level in PRACTICE:
        piano(room, at, key, level * 1.37, end - at, visible=True)
    # The dissonant E flat over C major becomes the seventh of Dad's F9.
    chord(room, 0.16, [48, 55, 59], 0.65, 1.64)
    chord(room, 8.984, [53, 57, 60], 1.07, 1.92)
    bass(room, 8.984, 29, 0.65)
    piano(room, 9.37, 67, 1.13, 0.61)
    piano(room, 9.64, 65, 0.61, 0.55)
    room = hall(room, 0.94, 0.021, 5140, 0.32)
    stage = stereo()
    for at, key, end, level in CONCERT:
        piano(stage, at, key, level * 1.48, end - at, visible=True)
    for at, notes, level, d in [
        (32.99, [36, 48, 59], 0.88, 1.41),
        (34.40, [40, 48, 55], 0.72, 0.83),
        (35.49, [41, 48, 52], 0.88, 1.33),
        (36.93, [43, 50, 57], 0.8, 1.03),
        (38.21, [36, 48, 55, 59], 0.8, 1.94),
        (40.96, [41, 48, 57], 1.23, 2.05),
    ]:
        chord(stage, at, notes, level, d)
    piano(stage, 41.27, 67, 1.15, 1.3)
    stage = hall(stage, 2.17, 0.031, 4920, 0.62)
    y = stereo()
    # An affectionate walking bass picks up the joke. The last note in
    # every other bar answers the question. The keyboard clicks fall between.
    for i, pitch in enumerate(
        [
            29,
            36,
            38,
            39,
            40,
            35,
            33,
            40,
            38,
            33,
            31,
            32,
            33,
            38,
            36,
            35,
            34,
            33,
            31,
            38,
            36,
            34,
            33,
            32,
            31,
            38,
            36,
            35,
            34,
            29,
            36,
            31,
        ]
    ):
        bass(y, 11.24 + 0.62 * i, pitch, 0.66 + (0.12 if i % 4 == 0 else 0))
    brushes(y, 11.24, 0.62, 32)
    for i, notes in enumerate(
        [
            [53, 57, 63, 67],
            [52, 55, 59, 64],
            [53, 60, 64, 69],
            [52, 55, 59],
            [53, 57, 63],
            [52, 55, 62],
            [53, 57, 60, 65],
            [52, 57, 62],
        ]
    ):
        at = 11.24 + 2.48 * i
        chord(y, at, notes, 0.60, 1.14)
        chord(y, at + 1.23, notes[1:], 0.51, 0.38)
        if i in (1, 4, 5):
            chord(y, at + 1.68, notes[-2:], 0.39, 0.29)
    for at, key, v in [
        (11.57, 72, 0.88),
        (12.08, 69, 0.67),
        (12.44, 67, 0.69),
        (13.73, 63, 0.81),
        (14.62, 64, 0.7),
        (15.01, 67, 0.81),
        (16.64, 65, 0.73),
        (17.24, 62, 0.78),
        (18.14, 64, 0.84),
        (20.49, 60, 0.75),
        (20.92, 64, 0.78),
        (21.75, 69, 0.94),
        (23.33, 67, 0.74),
        (24.56, 72, 0.79),
        (25.79, 69, 0.74),
        (26.62, 67, 0.76),
        (27.72, 63, 0.58),
        (28.15, 63, 0.79),
        (28.68, 65, 0.69),
        (29.51, 62, 0.75),
        (30.98, 60, 1.03),
    ]:
        piano(y, at, key, v)
    strings(y, 22.18, 5.46, [41, 48, 57], 1.01)
    strings(y, 26.39, 6.40, [38, 45, 53, 60], 1.39)
    # The first few seconds at the door belong entirely to the two actors.
    strings(y, 48.22, 7.02, [38, 45, 53], 1.36)
    strings(y, 53.52, 5.82, [34, 41, 50, 57], 1.53)
    strings(y, 57.97, 6.24, [36, 43, 52], 1.25)
    strings(y, 61.86, 5.07, [38, 45, 53, 57], 1.31)
    strings(y, 65.54, 5.54, [34, 41, 50, 53, 60], 1.82)
    for at, key, v in [
        (50.13, 62, 0.78),
        (51.77, 60, 0.72),
        (54.68, 57, 0.83),
        (55.51, 53, 0.62),
        (57.26, 50, 0.68),
        (58.3, 55, 0.67),
        (59.62, 59, 0.51),
        (60.48, 62, 0.63),
        (63.45, 63, 0.91),
        (64.31, 63, 0.76),
        (66.18, 65, 0.78),
        (66.53, 69, 0.83),
        (67.79, 74, 0.94),
        (68.95, 72, 0.99),
    ]:
        piano(y, at, key, v)
    # Spring. A quicker pulse under the little stack of revisions.
    for at, notes in [
        (69.66, [41, 48, 57]),
        (71.36, [38, 45, 53]),
        (73.06, [34, 41, 50]),
        (74.76, [36, 43, 52]),
        (76.46, [41, 48, 57, 63, 67]),
    ]:
        chord(y, at, notes, 0.97, 1.71)
        strings(y, at - 0.55, 3.13, notes, 1.29)
    for i, key in enumerate(
        [65, 67, 69, 72, 69, 65, 69, 74, 72, 69, 65, 62, 64, 62, 60, 62, 63, 63, 67, 72]
    ):
        piano(y, 69.66 + 0.425 * i, key, 0.67 + 0.11 * (i % 4 == 0))
    # The last phrase shares the notes of The Last Bus, but never resolves
    # until Evan answers Mark on his own terms.
    strings(y, 79.3, 5.79, [38, 45, 52], 1.16)
    strings(y, 83.91, 6.41, [34, 41, 50, 57], 1.12)
    strings(y, 88.35, 5.22, [33, 40, 49], 1.34)
    for at, key, v in [
        (79.48, 50, 0.84),
        (80.21, 57, 0.7),
        (81.36, 64, 0.76),
        (82.69, 62, 0.68),
        (83.91, 57, 0.59),
        (85.31, 61, 0.79),
        (85.87, 62, 0.71),
        (87.63, 65, 0.85),
        (89.51, 64, 0.89),
        (90.24, 61, 0.54),
        (91.75, 57, 0.67),
    ]:
        piano(y, at, key, v)
    for at, key, end, level in CLOSING:
        piano(y, at, key, level * 1.4, end - at, visible=True)
    chord(y, 93.75, [41, 48, 57, 67], 1.37, 2.55)
    strings(y, 92.89, 3.63, [41, 48, 57, 60, 67], 1.73)
    t = timeline(FRAMES)
    score = hall(y, 2.0, 0.029, 3770, 0.41)
    level = curve(
        t,
        (0, 1),
        (11.27, 0.93),
        (12.9, 0.82),
        (17.9, 0.74),
        (22.0, 0.66),
        (26.7, 0.72),
        (30.6, 0.87),
        (32.88, 0.97),
        (34.5, 0),
        (47, 0.52),
        (55.4, 0.84),
        (57.2, 0.73),
        (65, 0.81),
        (68.67, 1.12),
        (69.8, 0.80),
        (75.6, 0.82),
        (76.7, 1.07),
        (78.8, 1.1),
        (79.89, 0.77),
        (85.5, 0.78),
        (89.85, 0.72),
        (91.86, 0.23),
        (92.91, 0.16),
        (93.11, 1),
        (95.48, 1.1),
        (96.42, 0),
    )
    return room + stage + score * level[:, None]
