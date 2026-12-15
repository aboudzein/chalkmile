"""Original music and sound design. No sample libraries or streamed audio.
Generate the mix at 48 kHz. Adjust levels in linear units, measure in LUFS."""

import json
import subprocess

import numpy as np
import soundfile as sf
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, fftconvolve, resample_poly, sosfilt

from dialogue import BREAK, CACHE, LENGTH, SCRIPT, SPEAKERS, SR, captions, takes
from timing import END, EVAN_RING, NADIA_PICKUP, ON_CALL, REPLAY_RING, cue_time, screen_time

N = int(SR * LENGTH)
rng = np.random.default_rng(18026)
tau = np.pi * 2


def timeline(n):
    return np.arange(n) / SR


def clock(d):
    return timeline(round(SR * d))


def noise(n):
    return rng.standard_normal(n)


def filter_(x, low=0, high=0, n=2):
    if low and high:
        sos = butter(n, [low, high], fs=SR, btype="band", output="sos")
    elif low:
        sos = butter(n, low, fs=SR, btype="high", output="sos")
    else:
        sos = butter(n, high, fs=SR, btype="low", output="sos")
    return sosfilt(sos, x)


def norm(x):
    return x / (np.mean(x**2) ** 0.5 + 1e-12)


def band(count, lo, hi):
    return norm(filter_(noise(count), lo, hi))


def curve(t, *points):
    x, y = zip(*points)
    return np.interp(t, x, y)


def soft(t, a, b):
    x = np.clip((t - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def trim(x, a=0.007, b=0.013):
    t = timeline(len(x))
    return x * soft(t, 0, a) * soft(t, t[-1], t[-1] - b)


def stereo():
    return np.zeros((N, 2), dtype=np.float32)


def put(y, t, x, pan=0, level=1):
    a = round(t * SR)
    b = min(len(y), a + len(x))
    if a >= b:
        return
    y[a:b, 0] += (x * level * np.sqrt(1 - pan))[: b - a]
    y[a:b, 1] += (x * level * np.sqrt(1 + pan))[: b - a]


def place(y, cue, x, pan=0, level=1):
    """Start an effect at its drawing cue. Keep the samples at their original pitch."""
    put(y, screen_time(cue), x, pan, level)


def hall(y, duration, delay, tone, wet):
    # Decaying, filtered room response and early reflections.
    t = clock(duration)
    output = y.copy()
    for k in (0, 1):
        ir = band(len(t), 120, tone) * np.exp(-6.63 * t / duration) * soft(t, delay, delay + 0.034)
        ir /= np.linalg.norm(ir)
        for j in (1, 1.51, 1.98, 2.83, 3.21, 4.51):
            ir[round((j + 0.12 * k) * delay * SR)] += (0.49 / j) * rng.choice([1, -1])
        ir = ir.astype("float32")
        output[:, k] += wet * fftconvolve((y[:, k] * 0.8 + y[:, 1 - k] * 0.2), ir)[: len(y)]
    return output


def performance(script=SCRIPT):
    y = stereo()
    for actor, t, x, rate in takes(script):
        x = resample_poly(x, SR // rate, 1)
        x = filter_(x, 97 if actor == "sam" else 78, 10600)
        x += 0.178 * filter_(x, 1700, 5170)
        # A light compressor, driven by the local voiced envelope. Never gate breaths.
        rms = np.sqrt(np.maximum(1e-12, uniform_filter1d(x * x, int(0.070 * SR))))
        reference = np.percentile(rms, 85)
        x = x * (0.115 / reference)
        gain = np.clip((np.maximum(0.025, rms * 0.115 / reference) / 0.098) ** (-0.26), 0.56, 1.37)
        x = trim(x * gain, 0.005, 0.009)

        who = SPEAKERS[actor]
        pan = {
            "Sami": 0.086,
            "Maya": 0.064,
            "Northstar AI": -0.082,
            "Nadia": -0.043,
            "Mark": 0.128,
            "Evan": -0.073,
            "Driver": -0.25,
        }[who]
        if actor == "sam":
            x *= 0.87
        if who == "Northstar AI":
            # The private preview stays in the headset and never reaches the family line.
            x = 0.87 * filter_(x, 215, 6600, 3) + 0.117 * x
            put(y, t + 0.017, x, pan, 0.047)
        if who == "Driver":
            x = filter_(x, 184, 4200, 3) * 0.98
            put(y, t + 0.081, filter_(x, 240, 2900), 0.32, 0.178)
            put(y, t + 0.187, x, 0.01, 0.07)
        if who == "Mark":
            x *= 0.96
        # Match the receiver to the listening point of the camera.
        if who in ("Maya", "Nadia"):
            time = t + timeline(len(x))
            if script is SCRIPT:
                # Other performances (e.g. the course guide) have their own clock.
                time = cue_time(time)
            phone = curve(
                time,
                (0, 0.93),
                (4.73, 0.93),
                (5.38, 0.45),
                (7.53, 0.47),
                (9, 0),
                (13.34, 0),
                (13.49, 0.86),
                (13.91, 0.86),
                (14.12, 0),
                (15.98, 0),
                (16.23, 0.71),
                (17.92, 0),
                (54.36, 0),
                (54.6, 0.79),
                (55.52, 0.79),
                (55.9, 0.0),
                (ON_CALL + 15.36, 0.0),
                (ON_CALL + 15.68, 0.74),
                (ON_CALL + 18.87, 0.74),
                (ON_CALL + 19.05, 0),
                (ON_CALL + 22.18, 0),
                (ON_CALL + 22.43, 0.84),
                (ON_CALL + 37.33, 0.84),
                (ON_CALL + 37.65, 0),
                (ON_CALL + 41.32, 0),
                (ON_CALL + 41.56, 0.71),
                (ON_CALL + 43.23, 0.71),
                (ON_CALL + 43.47, 0),
                (END, 0),
            )
            x = (1 - phone) * x + phone * 1.07 * filter_(x, 268, 3940, 3)
        if t > screen_time(ON_CALL + 39.4):
            x *= 0.96
        x = 0.57 * np.tanh(x / 0.57)
        put(y, t, x, pan)
    return hall(y, 0.54, 0.013, 4120, 0.062)


def rain():
    y = stereo()
    t = timeline(N)
    levels = curve(
        cue_time(t),
        (0, 0.15),
        (6.6, 0.15),
        (7.52, 1.23),
        (9.8, 0.86),
        (12.65, 0.71),
        (13.95, 0.17),
        (15.85, 0.16),
        (16.4, 0.63),
        (17.99, 0.49),
        (19.09, 0.31),
        (22.9, 0.66),
        (24.58, 0.11),
        (31.9, 0.12),
        (32.79, 0.58),
        (33.83, 0.41),
        (34.14, 0.1),
        (36.66, 0.14),
        (37.05, 0.7),
        (38.69, 0.23),
        (39.62, 0.74),
        (41.46, 0.63),
        (45.86, 0.51),
        (46.04, 0.04),
        (49.95, 0.05),
        (50.4, 0.61),
        (52.9, 0.53),
        (53.18, 0.14),
        (59.1, 0.14),
        (59.43, 0.76),
        (60.91, 0.68),
        (61.42, 0),
        (ON_CALL, 0),
        (ON_CALL + 0.24, 1.14),
        (ON_CALL + 2.49, 0.9),
        (ON_CALL + 2.84, 0.08),
        (ON_CALL + 30.5, 0.09),
        (ON_CALL + 30.74, 0.39),
        (ON_CALL + 33.41, 0.32),
        (ON_CALL + 33.7, 0.086),
        (ON_CALL + 41.7, 0.11),
        (ON_CALL + 41.98, 0.62),
        (ON_CALL + 43.33, 0.21),
        (ON_CALL + 43.61, 0.079),
        (ON_CALL + 45.26, 0.07),
        (ON_CALL + 45.7, 0),
    )
    for k in range(2):
        gust = (
            1
            + 0.14 * np.sin(t * 0.85 + k * 0.7)
            + 0.13 * np.sin(t * 1.94 + k * 2.7)
            + 0.08 * np.sin(t * 0.17 + 2)
        )
        y[:, k] = (
            levels
            * gust
            * (band(N, 824, 7500) * 0.0028 + band(N, 350, 2300) * 0.0036 + band(N, 56, 430) * 0.0034)
        )
        y[:, k] += band(N, 36, 158) * 0.0023 + band(N, 3600, 12000) * 0.00037
    # Tiny, irregular impacts on different surfaces.
    for sec in np.arange(0, LENGTH - 0.5, 0.028):
        position = sec + rng.random() * 0.027
        u = clock(rng.uniform(0.012, 0.052))
        freq = rng.uniform(950, 4350)
        value = np.sin(tau * freq * u * (1 + u * 2.8)) * 0.47 + band(len(u), 1180, 6770) * 0.71
        x = value * np.exp(-u * rng.uniform(115, 486)) * np.minimum(u * 4451, 1)
        put(
            y,
            position,
            x,
            rng.uniform(-0.98, 0.98),
            rng.uniform(0.002, 0.012) * levels[round(position * SR)],
        )
    for sec in [
        7.61,
        8.72,
        9.22,
        9.79,
        10.75,
        12.73,
        16.66,
        18.54,
        20.13,
        21.38,
        22.65,
        23.11,
        33.49,
        37.35,
        40.42,
        43.42,
        44.57,
        50.51,
        51.44,
        52.61,
        59.72,
        60.38,
        ON_CALL + 0.63,
        ON_CALL + 1.27,
        ON_CALL + 2.15,
        ON_CALL + 42.28,
    ]:
        u = clock(0.48)
        f = rng.uniform(490, 825)
        x = 0.75 * np.sin(tau * u * f * (1 + u * 2.8)) * np.exp(-55 * u)
        x += 0.26 * np.sin(tau * u * f * 2.7) * np.exp(-91 * u)
        x += 0.65 * band(len(u), 850, 5880) * np.exp(-202 * u)
        x *= soft(u, 0, 0.00083)
        place(
            y,
            sec,
            x,
            rng.uniform(-0.65, 0.65),
            0.026 if 7.5 < sec < 10 or 50 < sec < 53 else 0.015,
        )
    # Gently lapping water and the low roll of a distant storm.
    for sec in [6.71, 17.86, 22.12, 37.09, 49.95, ON_CALL + 0.01, ON_CALL + 29.81, ON_CALL + 41.12]:
        u = clock(6.8)
        x = (
            (0.006 * band(len(u), 30, 76) + 0.0019 * band(len(u), 82, 213))
            * soft(u, 0, 1.18)
            * np.exp(-0.44 * u)
        )
        place(y, sec, trim(x, 0.45, 1.64), rng.uniform(-0.38, 0.38))
    for sec in [17.89, 18.54, 19.85, 20.44, 21.35]:
        u = clock(2.52)
        x = (band(len(u), 138, 436) + 0.26 * band(len(u), 890, 2158)) * 0.0056
        place(y, sec, trim(x, 0.93, 1.41), rng.uniform(-0.88, 0.88))
    return y


def foley():
    y = stereo()
    # Phone vibrating through a padded coat.
    for sec in [12.49]:
        u = clock(0.77)
        f = 149 + 2.6 * np.sin(32 * u)
        osc = tau * np.cumsum(f) / SR
        x = (
            np.sin(osc)
            + 0.51 * np.sin(osc * 2)
            + 0.29 * np.sin(osc * 3)
            + 0.17 * band(len(u), 270, 1446)
        )
        place(y, sec, trim(x, 0.09, 0.12), -0.23, 0.023)
    # Cloth and fingers moving across the desk. The two presses are distinct.
    for sec in [
        1.79,
        7.65,
        8.81,
        9.46,
        11.21,
        12.94,
        13.26,
        16.62,
        22.83,
        31.12,
        36.8,
        42.75,
        43.63,
        49.36,
        51.9,
        54.2,
        54.77,
        ON_CALL + 2.65,
        ON_CALL + 3.45,
        ON_CALL + 11.8,
        ON_CALL + 13.39,
        ON_CALL + 20.74,
        ON_CALL + 21.88,
        ON_CALL + 26.9,
        ON_CALL + 34.21,
        ON_CALL + 36.2,
        ON_CALL + 39.08,
        ON_CALL + 41.96,
        ON_CALL + 45.32,
    ]:
        u = clock(0.57)
        x = band(len(u), 450, 1380) + 0.39 * band(len(u), 1810, 4100)
        place(y, sec, x * soft(u, 0, 0.11) * np.exp(-u * 4.7), rng.uniform(-0.44, 0.44), 0.0049)
    for sec in [
        1.12,
        1.28,
        2.26,
        4.62,
        6.48,
        6.77,
        14.91,
        15.01,
        24.51,
        25.28,
        27.82,
        28.11,
        28.48,
        31.82,
        33.89,
        35.14,
        37.71,
        38.74,
        56.31,
        57.51,
        ON_CALL + 4.57,
        ON_CALL + 4.65,
        ON_CALL + 7.43,
        ON_CALL + 7.63,
        ON_CALL + 14.73,
        ON_CALL + 17.3,
        ON_CALL + 17.64,
        ON_CALL + 19.28,
        ON_CALL + 21.73,
        ON_CALL + 22.7,
        ON_CALL + 28.31,
        ON_CALL + 29.1,
        ON_CALL + 29.3,
        ON_CALL + 30.78,
        ON_CALL + 30.88,
        ON_CALL + 31.45,
        ON_CALL + 31.68,
        ON_CALL + 31.81,
        ON_CALL + 32.41,
        ON_CALL + 32.55,
        ON_CALL + 33.08,
        ON_CALL + 35.56,
        ON_CALL + 40.21,
    ]:
        u = clock(0.13)
        x = (
            np.sin(tau * u * rng.uniform(273, 561)) * np.exp(-56 * u)
            + band(len(u), 670, 4900) * np.exp(-173 * u) * 1.07
        )
        place(y, sec, trim(x, 0.001), -0.26, 0.016 if ON_CALL + 30 < sec < ON_CALL + 33.55 else 0.009)
    # Northstar alert, tuned to the score.
    for sec, f in [
        (0.03, 659.25),
        (0.16, 987.77),
        (29.17, 659.25),
        (29.29, 987.77),
        (45.962, 659.25),
        (46.1, 987.77),
        (ON_CALL + 22.595, 659.25),
        (ON_CALL + 22.73, 987.77),
    ]:
        u = clock(1.2)
        x = (np.sin(tau * f * u) + 0.14 * np.sin(tau * 2.014 * f * u)) * np.exp(-5.47 * u)
        place(y, sec, trim(x, 0.009), -0.23, 0.023 if sec < 1 else 0.032)
    # Threshold of hearing, then the bus becomes a real machine.
    arrival = 32.57
    u = clock(screen_time(arrival + 28.5) - screen_time(arrival))
    bus = cue_time(screen_time(arrival) + u) - arrival
    f = curve(bus, (0, 61), (4, 72), (6.13, 67), (7.45, 55), (9, 37), (11, 39), (21, 38), (28, 39))
    phase = np.cumsum((f + 0.47 * np.sin(4.5 * u) + 0.12 * np.cos(19 * u)) * tau / SR)
    engine = sum(
        (1.3 / (k + 0.46)) * np.sin(phase * k + 0.17 * np.sin(u * (0.73 + k * 1.4)))
        for k in (1, 2, 3, 4, 6, 8)
    )
    engine += 0.38 * band(len(u), 51, 159) + 0.09 * band(len(u), 255, 709)
    envelope = curve(
        bus,
        (0, 0),
        (4, 0.0037),
        (5.9, 0.014),
        (7.02, 0.044),
        (8.7, 0.019),
        (9.4, 0.0129),
        (12.12, 0.011),
        (17, 0.0045),
        (22, 0.0027),
        (24, 0),
        (28, 0),
    )
    pan = curve(bus, (0, -0.96), (6, -0.71), (8.55, -0.11), (10, -0.38))
    # The idling bus drops away as we cut to the private audio feed.
    cabin = curve(
        bus, (0, 1), (13.11, 1), (13.42, 0.07), (17.45, 0.04), (17.92, 1.48), (20.56, 1.3), (20.72, 0)
    )
    place(y, arrival, engine * envelope * cabin, pan)
    u = clock(3.54)
    x = band(len(u), 139, 677) + 0.32 * band(len(u), 857, 3027)
    place(
        y,
        38.02,
        x * curve(u, (0, 0), (1, 0.005), (1.76, 0.016), (2.9, 0.006), (3.53, 0)),
        curve(u, (0, -0.8), (2, -0.47), (3.5, 0.08)),
    )
    # Compressed air, tire spray, metal, folding doors and mechanical stops.
    for sec, level, lo, hi, duration in [
        (39.15, 0.013, 770, 5110, 1.9),
        (39.58, 0.017, 376, 2147, 1.7),
        (40.54, 0.014, 274, 3549, 1.18),
        (40.98, 0.009, 595, 3417, 1.1),
    ]:
        u = clock(duration)
        x = band(len(u), lo, hi) * np.exp(-1.78 * u / duration)
        place(y, sec, trim(x, 0.116, 0.49), -0.38, level)
    u = clock(1.68)
    phase = np.cumsum((1221 - 264 * u + 6.1 * np.sin(28 * u)) * tau / SR)
    x = (np.sin(phase) + 0.4 * np.sin(1.997 * phase) + 0.38 * np.sin(0.5 * phase)) * (
        1 + 0.28 * np.sin(u * 27)
    )
    place(y, 39.24, trim(x, 0.53, 0.62), -0.34, 0.0076)
    for sec, level in [(NADIA_PICKUP, 0.011), (40.57, 0.032), (41.35, 0.029), (41.48, 0.011)]:
        u = clock(0.39)
        x = np.exp(-21 * u) * (
            np.sin(tau * (130 - 12 * u) * u) + 0.39 * np.sin(tau * 310 * u)
        ) + 0.52 * band(len(u), 116, 1640) * np.exp(-36 * u)
        place(y, sec, trim(x, 0.003), -0.32, level)
    return hall(y, 0.91, 0.022, 3908, 0.15)


def hz(k):
    return 440 * 2 ** ((k - 69) / 12)


def felt(k, velocity, d=5.85):
    # Detuned wire choir, a very soft felt strike, and the soundboard.
    f = hz(k)
    t = clock(d)
    note = np.zeros_like(t)
    for i, w in enumerate([1, 0.56, 0.20, 0.163, 0.071, 0.043, 0.028, 0.019, 0.008, 0.006]):
        j = i + 1
        fall = (0.46 + 0.40 * (f / 420) ** 0.62) * (1 + 0.39 * i)
        partial = f * j * np.sqrt(1 + (j * j - 1) * (0.000035 + 0.00018 * (f / 860) ** 2))
        if partial > 11200:
            break
        for dt, mul in [(-0.00137, 0.244), (0.00015, 0.511), (0.00118, 0.245)]:
            phase = rng.uniform(-0.73, 0.73)
            note += w * mul * np.sin(tau * partial * (1 + dt) * t + phase) * np.exp(-fall * t)
    hammer = band(len(t), 173, 1832) * 0.047 * np.exp(-35 * t)
    x = trim(note + hammer, 0.006, 0.65) * 0.021 * velocity
    return x


def string(k, d, volume, pan, darker=False):
    # Quiet, independently bowed strings. A slight drift into pitch with each bow.
    t = clock(d)
    f = hz(k)
    out = np.zeros_like(t)
    for layer in range(3):
        vibrato = rng.uniform(3.72, 5.03)
        slip = rng.uniform(-0.0031, 0.0031)
        freq = f * (
            1
            + slip
            - 0.004 * np.exp(-9 * t)
            + 0.0027 * np.sin(tau * vibrato * t) * soft(t, 0, 0.56)
            + 0.0018 * np.sin(2.2 * t + layer * 2)
        )
        phase = tau * np.cumsum(freq) / SR + rng.uniform(0, tau)
        note = sum(
            a * np.sin(phase * (i + 1))
            for i, a in enumerate([1, 0.58, 0.33, 0.18, 0.11, 0.067, 0.042, 0.031, 0.026])
        )
        out += note * (0.84 + 0.16 * np.sin(3.8 * t + 1.38 * layer))
    x = filter_(out, 42, 672 if darker else 1360)
    x = norm(x) * (0.91 + 0.083 * np.sin(2.4 * t))
    x += band(len(t), 700, 1706) * 0.024
    x *= 0.0069 * volume * soft(t, 0, min(2.25, d * 0.42)) * soft(t, d, d - min(2.31, d * 0.42))
    return x


def score():
    y = stereo()
    # Sami's question. Two upper notes recur on the desk chime and the last bus.
    motif = [
        (0.62, 69, 0.68),
        (2.14, 64, 0.55),
        (4.28, 62, 0.71),
        (5.72, 57, 0.48),
        (6.35, 53, 0.32),
        (8.24, 48, 0.38),
        (10.55, 57, 0.47),
        (12.04, 60, 0.33),
        (14.91, 65, 0.49),
        (16.81, 64, 0.57),
        (18.94, 50, 0.83),
        (19.02, 57, 0.71),
        (19.68, 65, 0.97),
        (20.45, 69, 0.77),
        (22.06, 72, 0.47),
        (23.35, 69, 0.56),
        (24.94, 55, 0.61),
        (25.2, 62, 0.61),
        (26.08, 65, 0.73),
        (27.97, 64, 0.51),
        (29.93, 60, 0.55),
        (30.87, 57, 0.41),
        (32.44, 53, 0.46),
        (34.82, 48, 0.42),
        (35.11, 55, 0.36),
        (37.75, 52, 0.59),
        (38.12, 59, 0.54),
        (39.51, 62, 0.44),
        (43.03, 45, 0.46),
        (43.75, 57, 0.56),
        (44.92, 60, 0.49),
        (46.14, 64, 0.56),
        (47.83, 65, 0.71),
        (49.43, 69, 0.84),
        (50.12, 53, 0.52),
        (51.41, 72, 0.71),
        (52.16, 40, 0.63),
        (52.54, 52, 0.62),
        (53.52, 59, 0.55),
        (54.82, 62, 0.67),
        (56.33, 64, 0.56),
        (57.45, 65, 0.54),
        (58.85, 64, 0.68),
        (60.72, 57, 0.54),
        (61.12, 38, 0.79),
        (63.34, 50, 0.54),
        (64.89, 57, 0.64),
        (66.18, 60, 0.62),
        (67.37, 65, 0.79),
        (68.15, 69, 0.63),
        (69.84, 64, 0.69),
        (71.17, 62, 0.57),
        # The unanswered question is left utterly bare.
        (77.43, 69, 0.49),
        (78.27, 64, 0.42),
        (79.68, 62, 0.40),
        (81.22, 57, 0.38),
        (83.78, 46, 0.78),
        (83.93, 53, 0.81),
        (84.19, 57, 0.66),
        (84.41, 65, 0.88),
        (84.72, 69, 0.86),
        (85.73, 64, 0.71),
        (86.44, 62, 0.86),
        (87.35, 50, 0.64),
        (87.46, 57, 0.55),
        (87.54, 65, 0.41),
    ]
    for sec, k, v in motif:
        pan = np.clip((k - 60) * 0.017, -0.44, 0.47)
        put(y, sec, felt(k, v), pan)
    # The harmonies open slowly under the flashback, then narrow to one note.
    for sec, d, v, chord in [
        (4.1, 7.42, 0.41, [38, 45, 53]),
        (10.11, 7.32, 0.32, [41, 48, 57]),
        (15.64, 7.01, 0.59, [34, 41, 57, 62]),
        (19.56, 8.27, 0.84, [38, 45, 53, 60, 64]),
        (24.23, 7.82, 0.66, [36, 43, 52, 60]),
        (28.63, 7.3, 0.55, [34, 41, 53, 57]),
        (33.8, 7.64, 0.54, [33, 40, 48, 55]),
        (37.89, 5.67, 0.42, [40, 47, 50]),
        (42.02, 6.74, 0.48, [38, 45, 57]),
        (46.05, 7.59, 0.73, [41, 48, 57, 60]),
        (51.48, 6.24, 0.61, [40, 47, 55, 62]),
        (55.54, 8.18, 0.73, [34, 41, 50, 57]),
        (60.13, 8.63, 0.66, [38, 45, 53, 60, 64]),
        (65.46, 7.24, 0.84, [34, 41, 53, 57, 64]),
        (69, 4.67, 0.58, [36, 43, 52, 55]),
        (78.45, 6.59, 0.41, [38, 45, 53]),
        (82.29, 7.22, 1, [34, 41, 53, 57, 60, 65]),
        (85.56, 4.21, 0.75, [38, 45, 53, 62]),
    ]:
        for j, k in enumerate(chord):
            pan = (0.35 if j % 2 else -0.42) + rng.uniform(-0.2, 0.2)
            x = string(k, d, v * (1 - 0.085 * j), pan, k < 49)
            put(y, sec + 0.09 * j, x, pan)
    y = hall(y, 3.43, 0.033, 3670, 0.61)
    t = timeline(N)
    y *= curve(
        t,
        (0, 1.03),
        (17, 0.95),
        (19.4, 1.18),
        (26, 1.07),
        (28, 0.89),
        (40, 0.8),
        (41.9, 0.37),
        (42.98, 0.77),
        (49, 1.09),
        (52, 0.85),
        (56, 0.79),
        (63, 0.97),
        (69, 1.16),
        (71, 0.95),
        (72.2, 0.53),
        (72.83, 0),
        (77.3, 0),
        (77.55, 1),
        (80, 0.96),
        (81.6, 0.81),
        (83.07, 0.75),
        (84.48, 1.38),
        (87.27, 1.39),
        (89.43, 0),
    )[:, None]
    return y


def call_effects():
    y = stereo()
    # Enter is only pressed yesterday. Cut the desk noise on the near miss.
    for sec, f, level in [
        (2.066, 248, 0.064),
        (2.088, 622, 0.036),
        (2.18, 384, 0.051),
        (2.2, 661, 0.017),
        (33.92, 481, 0.027),
        (54.8, 227, 0.032),
        (54.865, 470, 0.012),
        (ON_CALL + 2.716, 1048, 0.013),
        (ON_CALL + 3.379, 693, 0.006),
        (ON_CALL + 3.66, 526, 0.005),
        (ON_CALL + 12.78, 227, 0.032),
        (ON_CALL + 12.85, 470, 0.013),
        (ON_CALL + 22.31, 324, 0.036),
        (ON_CALL + 22.35, 754, 0.017),
        (ON_CALL + 36.607, 243, 0.047),
        (ON_CALL + 36.691, 489, 0.029),
        (ON_CALL + 38.48, 352, 0.011),
    ]:
        u = clock(0.18)
        x = (np.sin(tau * u * f) + 0.64 * band(len(u), 350, 3300)) * np.exp(-u * 59)
        place(y, sec, trim(x, 0.002), -0.09, level)
    # Graphite changes pitch twice per turn as it runs across the grain.
    # Keep a separate noise source so changes here never change the score.
    u = clock(0.662)
    fibre = np.random.default_rng(815).standard_normal(len(u))
    p = 0.42 * (u / 0.662) + 0.58 * soft(u, 0, 0.662)
    angle = tau * (1.096 * p - 0.158)
    drag = 0.5 + 0.5 * np.sin(2 * angle + 0.81)
    scrape = norm(filter_(fibre, 1100, 3500)) * 0.0053 * (0.42 + 0.6 * drag)
    scrape += norm(filter_(fibre, 3400, 7300)) * 0.0029 * (1 - 0.56 * drag)
    scrape *= (0.43 + 0.57 * np.sin(np.pi * u / 0.662)) * (1 + 0.17 * np.sin(48 * angle))
    place(y, ON_CALL + 2.715, trim(scrape, 0.024, 0.048), 0.09)
    # The engineer's phone vibrates against hardwood. Let the second buzz cut off on touch.
    for sec, d in [
        (EVAN_RING, 0.51),
        (53.99, 0.80),
        (ON_CALL + REPLAY_RING, 0.32),
        (ON_CALL + 12.29, 0.48),
    ]:
        u = clock(d)
        p = tau * np.cumsum((159 + 4.8 * np.sin(33 * u)) * (0.82 + 0.18 * soft(u, 0.01, 0.085))) / SR
        buzz = 0.73 * np.sin(p) + 0.33 * np.sin(2 * p) + 0.35 * np.sin(3 * p) + 0.16 * np.sin(4 * p)
        buzz += 0.18 * band(len(u), 390, 2140) * np.maximum(0, np.cos(p)) ** 5
        place(y, sec, trim(buzz, 0.043, 0.04), 0.19, 0.044)
    # The next family cuts into the last syllable of Maya's question.
    ring = stereo()
    for sec, pan in [(ON_CALL + 38.595, 0.42), (ON_CALL + 39.07, 0.45)]:
        u = clock(0.57)
        x = sum(
            vol * np.sin(tau * u * f)
            for f, vol in [(587.33, 0.8), (738.72, 0.54), (1175, 0.27), (1481, 0.19), (2352, 0.084)]
        )
        x *= (0.74 + 0.26 * np.sin(tau * u * 22)) * soft(u, 0.41, 0.30)
        place(ring, sec, trim(x, 0.014, 0.11), pan, 0.029)
    return y + hall(ring, 0.66, 0.018, 3400, 0.13)


def pluck(k, beat, level):
    # A snapped, stopped cello. A touch of wood and bow at the front
    # of each note helps the pulse survive on phone speakers.
    t = clock(beat * 1.58)
    wave = np.zeros_like(t)
    for detune in (-0.0012, 0.0018):
        phi = tau * hz(k) * (1 + detune) * t * (1 + 0.009 * np.exp(-t * 33))
        for i, a in enumerate([1, 0.72, 0.44, 0.28, 0.23, 0.21, 0.15, 0.08]):
            wave += a * np.sin((1 + i) * phi + 0.21 * i) * np.exp(-(2.8 + i * 0.31) * t / beat)
    wave += band(len(t), 394, 2290) * 0.33 * np.exp(-46 * t)
    return trim(wave, 0.006, 0.083) * 0.009 * level


def impact(y, at, level, bottom=49):
    # Very low drum with a room tail, plus a brief attack an octave above.
    u = clock(1.64)
    p = tau * (bottom * u + 1.6 * (1 - np.exp(-u * 31)))
    wave = (np.sin(p) + 0.43 * np.sin(p * 2.02) + 0.23 * band(len(u), 61, 137)) * np.exp(-u * 5.97)
    put(y, at, trim(wave, 0.006), 0, 0.033 * level)


def film_score():
    # Sami's three-note question is also Evan’s unresolved phrase. Its second
    # appearance moves to the low strings and picks up the rhythm of his pencil.
    y = stereo()

    def piano(at, phrase):
        for i, (time, key, level) in enumerate(phrase):
            place(y, at + time, felt(key, level, 4.16), [-0.25, 0.17, -0.12, 0.32][i % 4])

    def bow(at, d, level, keys):
        d = screen_time(at + d) - screen_time(at)
        at = screen_time(at)
        for i, key in enumerate(keys):
            pan = [-0.35, 0.42, -0.54, 0.23, 0.58][i]
            put(y, at + i * 0.044, string(key, d, level * (1 - 0.13 * i), pan, key < 50), pan)

    def motion(at, beat, sequence, level):
        # Land on the same two cuts, with a steady pulse between them even
        # where a glance or a line of dialogue takes an extra beat.
        steps = 8 * len(sequence)
        beat = (screen_time(at + steps * beat) - screen_time(at)) / steps
        at = screen_time(at)
        for i, chord in enumerate(sequence):
            for j, n in enumerate((0, 2, 1, 2, 0, 2, 1, 3)):
                attack = [1, 0.41, 0.58, 0.68, 0.7, 0.39, 0.81, 0.57][j] * rng.uniform(0.94, 1.06)
                when = at + (8 * i + j) * beat
                put(
                    y, when, pluck(chord[n], beat * 1.59, level * attack), -0.28 if j % 2 == 0 else 0.24
                )
                if j == 0:
                    impact(y, when, 0.47 * level, hz(chord[0] - 12))
                if j in (2, 5):
                    t = clock(0.124)
                    tick = (band(len(t), 1523, 5077) + 0.63 * np.sin(1344 * tau * t)) * np.exp(-79 * t)
                    put(y, when - 0.003, trim(tick, 0.0009, 0.026), 0.38 - 0.17 * j, 0.007 * level)

    # Yesterday. The key hits in the gap. The first proper cadence is cut
    # short when the automated reply gives way to Nadia’s recorded voice.
    impact(y, screen_time(0.015), 0.81)
    bow(0.01, 2.26, 1.26, [38, 45, 52])
    motion(0.036, 0.247, [(38, 45, 50, 52)], 0.85)
    impact(y, screen_time(2.18), 0.84, 55)
    bow(2.48, 5.04, 1.04, [38, 45, 50])
    piano(2.53, [(0, 69, 0.70), (0.61, 64, 0.67), (1.74, 62, 0.59), (2.27, 50, 0.89)])
    # The pier and the paper boat.
    piano(
        7.42,
        [
            (0, 50, 0.86),
            (0.03, 57, 0.7),
            (0.09, 65, 0.97),
            (1.55, 64, 0.76),
            (2.51, 62, 0.72),
            (3.66, 57, 0.67),
            (5.07, 53, 0.46),
            (6.62, 55, 0.47),
            (6.68, 62, 0.65),
            (8.11, 69, 0.65),
            (9.35, 64, 0.57),
        ],
    )
    bow(7.05, 5.03, 1.37, [38, 45, 53, 62])
    bow(11.16, 6.73, 1.01, [34, 41, 53, 60])
    impact(y, screen_time(17.89), 0.7, 43.65)
    piano(
        17.92,
        [
            (0, 46, 0.87),
            (0.02, 53, 0.82),
            (0.12, 62, 0.81),
            (0.72, 65, 0.78),
            (1.75, 69, 0.66),
            (2.73, 67, 0.86),
            (3.34, 65, 0.6),
            (4.14, 64, 0.77),
            (5.66, 62, 0.71),
        ],
    )
    bow(17.62, 5.01, 1.49, [34, 41, 50, 57])
    bow(20.54, 4.51, 1.23, [36, 43, 52, 55])
    # A search gathers pace. The pulse stops on a dime for the AI.
    motion(
        24.47,
        0.303,
        [
            (38, 45, 50, 52),
            (38, 45, 53, 57),
            (34, 41, 50, 53),
            (36, 43, 52, 55),
            (38, 45, 50, 57),
            (33, 40, 48, 52),
        ],
        0.91,
    )
    motion(
        39.01, 0.2125, [(38, 45, 50, 53), (38, 45, 52, 57), (34, 41, 50, 53), (33, 40, 49, 52)], 1.05
    )
    bow(24.1, 6.32, 0.96, [38, 45, 50])
    bow(28.65, 5.48, 1.23, [34, 41, 53, 57])
    bow(33.38, 6.55, 1.18, [33, 40, 49])
    bow(38.71, 5.66, 1.51, [38, 45, 50, 53])
    bow(41.56, 5.1, 1.53, [33, 40, 49, 52])
    piano(
        29.4,
        [
            (0, 69, 0.93),
            (0.65, 65, 0.56),
            (1.31, 64, 0.72),
            (2.31, 62, 0.78),
            (4.58, 61, 0.97),
            (7.42, 64, 0.79),
            (10.17, 69, 0.63),
            (12.92, 65, 0.73),
            (14.41, 64, 0.9),
        ],
    )
    piano(
        50.27,
        [
            (0, 69, 0.95),
            (1.41, 64, 0.83),
            (2.56, 62, 0.96),
            (4.6, 57, 0.8),
            (5.37, 55, 0.66),
            (7.56, 52, 0.8),
            (8.98, 50, 1.34),
            (9.02, 57, 1.18),
            (9.11, 64, 0.94),
            (9.12, 69, 0.84),
            (9.55, 74, 1.01),
        ],
    )
    bow(50.3, 4.57, 1.3, [34, 41, 50, 53])
    bow(53.53, 6.17, 1.06, [36, 43, 55])
    bow(57.33, 4.61, 1.99, [38, 45, 53, 64])
    impact(y, screen_time(59.2), 1.43, 55)
    # Leave silence between the shorts. On Call starts with restrained bass,
    # warm piano and a plucked, syncopated version of the same question.
    b = ON_CALL
    impact(y, screen_time(b + 0.1), 0.92, 55)
    motion(
        b + 0.14, 0.35, [(38, 45, 52, 57), (38, 45, 53, 57), (36, 43, 52, 55), (41, 48, 53, 57)], 0.79
    )
    piano(
        b + 0.19,
        [
            (0, 57, 0.79),
            (0.84, 64, 0.7),
            (2.48, 62, 0.84),
            (3.78, 69, 0.68),
            (5.57, 67, 0.78),
            (6.26, 64, 0.59),
            (7.89, 60, 0.58),
            (8.58, 65, 0.85),
            (9.82, 69, 0.63),
            (10.95, 72, 0.56),
        ],
    )
    bow(b + 0.09, 4.24, 0.89, [38, 45, 52])
    bow(b + 5.73, 6.08, 0.92, [41, 48, 57, 60])
    # The phone interrupts just before resolution.
    bow(b + 13.89, 5.84, 1.14, [38, 45, 50])
    piano(b + 14.42, [(0, 50, 0.67), (2.09, 64, 0.72), (2.71, 62, 0.69), (4.69, 61, 0.64)])
    bow(b + 18.86, 5.71, 1.08, [33, 40, 49])
    motion(
        b + 20.78,
        0.245,
        [(38, 45, 53, 57), (38, 45, 52, 57), (34, 41, 50, 53), (36, 43, 52, 55), (33, 40, 49, 52)],
        1.06,
    )
    bow(b + 22.43, 5.46, 1.15, [38, 45, 53])
    bow(b + 26.1, 5.58, 1.53, [33, 40, 49, 52])
    piano(
        b + 22.68,
        [(0, 69, 0.83), (1.48, 64, 0.53), (2.42, 62, 0.92), (3.09, 61, 0.82), (4.95, 57, 0.63)],
    )
    impact(y, screen_time(b + 30.61), 1.42, 46.25)
    bow(b + 30.13, 4.29, 1.98, [34, 41, 50, 57, 62])
    bow(b + 32.82, 4.89, 1.57, [36, 43, 52, 55])
    motion(
        b + 30.61, 0.232, [(34, 41, 50, 57), (34, 41, 50, 53), (36, 43, 52, 55), (36, 43, 52, 57)], 0.97
    )
    piano(
        b + 30.63,
        [
            (0, 46, 1.13),
            (0.06, 57, 0.85),
            (0.18, 62, 0.76),
            (1.64, 65, 0.76),
            (2.89, 64, 0.71),
            (4.67, 67, 0.64),
            (5.7, 62, 0.82),
            (5.91, 50, 0.92),
        ],
    )
    # A little warmth as we go back to the people still waiting for the bus.
    piano(b + 39.79, [(0, 57, 0.64), (0.72, 64, 0.67), (1.98, 69, 0.84), (3.54, 64, 0.71)])
    bow(b + 39.46, 6.51, 1.15, [38, 45, 53, 62])
    y = hall(y, 2.46, 0.029, 3630, 0.51)
    t = cue_time(timeline(N))
    y *= curve(
        t,
        (0, 0.88),
        (1.79, 0.91),
        (2.45, 0.72),
        (4.71, 0.88),
        (6.92, 0.7),
        (7.49, 1.19),
        (8.45, 0.98),
        (12.41, 0.83),
        (17.46, 1.01),
        (20.48, 1.13),
        (22.75, 0.86),
        (24.6, 0.97),
        (28.94, 0.94),
        (29.47, 0.77),
        (31.96, 0.88),
        (33.78, 1.1),
        (36.45, 0.95),
        (39.56, 0.85),
        (40.21, 0.65),
        (42.25, 0.74),
        (44.57, 1.15),
        (45.84, 1.12),
        (46.15, 0),
        (50.26, 0),
        (50.4, 1.17),
        (52.9, 1.02),
        (53.31, 0.87),
        (58.78, 1.02),
        (59.27, 1.46),
        (60.61, 1.4),
        (61.44, 0),
        (b + 0.09, 0),
        (b + 0.24, 1.12),
        (b + 2.55, 1.03),
        (b + 4, 0.85),
        (b + 7.65, 0.86),
        (b + 10.75, 1.05),
        (b + 11.82, 0.75),
        (b + 12.1, 0),
        (b + 13.93, 0),
        (b + 14.29, 1),
        (b + 20.64, 0.93),
        (b + 22.4, 1),
        (b + 25.12, 1.19),
        (b + 26.52, 0.91),
        (b + 30.59, 1.07),
        (b + 31.52, 0.91),
        (b + 32.83, 0.88),
        (b + 35.71, 1.03),
        (b + 36.76, 0.91),
        (b + 37.18, 0.49),
        (b + 38.53, 0),
        (b + 39.71, 0),
        (b + 40.01, 0.87),
        (b + 43.28, 0.91),
        (b + 45.27, 0.46),
        (b + 45.65, 0),
    )[:, None]
    return y


def master():
    voice = performance()
    fx = rain() + foley() + call_effects()
    music = film_score()
    y = voice + fx + music
    for name, stem in [("dialogue", voice), ("effects", fx), ("music", music), ("total", y)]:
        print(
            name,
            "dBFS RMS and peak",
            20 * np.log10(np.array([np.mean(stem**2) ** 0.5, abs(stem).max()])),
        )
    for k in range(2):
        y[:, k] = trim(filter_(y[:, k], 25), 0.13, 0.71)
    # Leave a clean, independently playable splice between the two films.
    t = timeline(N)
    y *= (soft(t, BREAK - 0.015, BREAK - 0.52) + soft(t, BREAK + 0.025, BREAK + 0.31))[:, None]
    y *= soft(t, screen_time(ON_CALL + 45.91), screen_time(ON_CALL + 45.59))[:, None]
    # Measure once, then use a constant gain to preserve the intentional dynamics.
    temp = CACHE / "original.wav"
    sf.write(temp, y, SR, subtype="FLOAT")
    log = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-nostdin",
            "-i",
            str(temp),
            "-af",
            "loudnorm=I=-16:TP=-1.5:LRA=15:print_format=json",
            "-f",
            "null",
            "-",
        ],
        text=True,
        capture_output=True,
        check=True,
    ).stderr
    stats = json.loads(log[log.rindex("{") : log.rindex("}") + 1])
    gain = 10 ** ((-16 - float(stats["input_i"])) / 20)
    print("Original loudness", stats["input_i"], "LUFS, gain", gain)
    y *= gain
    hot = abs(y) > 0.66
    y[hot] = np.sign(y[hot]) * (0.66 + 0.157 * np.tanh((abs(y[hot]) - 0.66) / 0.157))
    print("% softened samples", hot.mean() * 100)
    sf.write(CACHE / "master.wav", y, SR, subtype="PCM_24")
    captions(CACHE)


if __name__ == "__main__":
    master()
