"""Stereo sound design: a little apartment, a hall, a cold street and a quiet office."""

import json
import subprocess

import numpy as np
import soundfile as sf
from scipy.ndimage import uniform_filter1d
from scipy.signal import resample_poly

from mix import SR, band, clock, curve, filter_, hall, put, rng, soft, tau, timeline, trim

from .music import FRAMES, music, stereo
from .script import WORK, performances


def dialogue():
    main = stereo()
    reflections = stereo()
    for role, at, x, rate in performances():
        a = resample_poly(x, SR // rate, 1)
        a = filter_(a, 78 if role != "young" else 97, 10100)
        a += 0.161 * filter_(a, 1750, 5110)
        env = np.sqrt(np.maximum(1e-12, uniform_filter1d(a * a, int(SR * 0.075))))
        gain = 0.111 / max(0.007, np.percentile(env, 84))
        gain = gain * np.clip((np.maximum(0.025, env * gain) / 0.096) ** (-0.25), 0.55, 1.34)
        # Keep the intake of breath and the break in his voice outside the door.
        wet = 0 if role in ("keys", "winter") else (0.046 if 42 < at < 69 else 0.13)
        level = {"dad": 0.95, "young": 0.96, "keys": 1, "winter": 1, "mark": 0.92, "evan": 1}[role]
        if at in (11.34, 66.49):
            level *= 0.66
        pan = {"dad": 0.126, "young": -0.12, "mark": 0.132, "evan": -0.086}.get(role, 0)
        voice = 0.57 * np.tanh(trim(a * gain * level, 0.006, 0.013) / 0.57)
        put(main, at, voice, pan)
        if wet:
            put(reflections, at, voice, pan, wet)
    return main + hall(reflections, 0.59, 0.019, 4080, 0.59) - reflections


def audience(y, at, count, duration, pan):
    # Palm, slap, fingertip contacts and early reflections. Keep some
    # individual rhythms distinct, particularly in the first half second.
    palms = []
    for _ in range(28):
        t = clock(0.21)
        pitch = rng.uniform(580, 1150)
        impact = band(len(t), 850, 4669) * 0.35 + band(len(t), 1470, 3010) * 0.58
        impact += 0.52 * band(len(t), 248, 534) + 0.78 * band(len(t), pitch * 0.83, pitch * 1.22)
        x = impact * np.exp(-t * rng.uniform(94, 152))
        x += np.roll(x, rng.integers(96, 213)) * 0.67
        x += np.roll(x, rng.integers(223, 438)) * 0.41
        x += np.sin(tau * pitch * t * (1 - 0.7 * t)) * np.exp(-t * 178) * 1.53
        x += 0.34 * band(len(t), 380, 1940) * np.exp(-t * 45)
        for n, amt in ((622, 0.27), (1080, 0.14), (1540, 0.09)):
            x += np.roll(x, n + rng.integers(-139, 162)) * amt
        x = trim(x, 0.0008, 0.038)
        palms.append(x / (abs(x).max() + 1e-8))
    for j in range(count):
        pos = at + rng.uniform(0.08, 0.79)
        delta = rng.uniform(0.196, 0.418)
        gain = rng.uniform(0.016, 0.049)
        angle = rng.uniform(-0.89, 0.89)
        if j < 4:
            pos = at + [0.024, 0.144, 0.266, 0.367][j]
            angle = [pan, -pan * 0.8, 0.14, -0.61][j]
            gain = [0.129, 0.117, 0.093, 0.074][j]
            delta = [0.327, 0.262, 0.408, 0.302][j]
        while pos < at + duration:
            strength = soft(pos, at + duration, at + duration * 0.67) * gain * rng.uniform(0.76, 1.23)
            put(y, pos, palms[rng.integers(len(palms))], angle, strength)
            pos += delta + rng.uniform(-0.036, 0.038)


def effects():
    y = stereo()
    t = timeline(FRAMES)
    for k in range(2):
        y[:, k] += band(FRAMES, 56, 183) * 0.0018 + band(FRAMES, 462, 2770) * 0.0006
        # The wind crosses the ramp diagonally, reaching the right channel later.
        w = t - 0.31 * k
        gust = 1 + 0.24 * np.sin(w * 1.46) + 0.26 * np.sin(w * 0.63) + 0.16 * np.sin(w * 3.11)
        wind = (
            band(FRAMES, 81, 365) * 0.0053
            + band(FRAMES, 330, 1130) * 0.0028
            + band(FRAMES, 1710, 3600) * 0.00105
        )
        wind += 0.00094 * np.sin(tau * (201 * w - 6.57 * np.cos(w * 1.27) + 1.2 * np.sin(w * 0.47)))
        envelope = curve(
            w,
            (0, 0.1),
            (30, 0.1),
            (31, 0.6),
            (33, 0.11),
            (40, 0),
            (41.6, 0.12),
            (42.53, 1.46),
            (46.65, 0.78),
            (51.45, 1.2),
            (53.38, 0.63),
            (57.46, 0.54),
            (64.23, 0.51),
            (68, 0.39),
            (69.83, 0),
            (96, 0),
        )
        y[:, k] += wind * gust * envelope
    # The old pendulum behind the piano and the rustle of wool.
    for i in range(33):
        u = clock(0.088)
        hit = band(len(u), 785, 3100) * np.exp(-85 * u) + np.sin(
            tau * (2061 - 297 * (i % 2)) * u
        ) * np.exp(-76 * u)
        put(y, 0.32 + i * 0.974, trim(hit, 0.0014, 0.022), 0.71, 0.0036)
    for sec in [
        1.84,
        3.12,
        5.66,
        6.83,
        8.65,
        10.25,
        11.48,
        13.12,
        17.38,
        20.13,
        23.66,
        24.88,
        28.95,
        30.41,
        35.58,
        37.76,
        39.52,
        41.29,
        42.92,
        44.65,
        47.64,
        50.34,
        54.49,
        57.38,
        60,
        62.01,
        65.2,
        66.28,
        67.8,
        68.7,
        72.53,
        74.84,
        76.49,
        79.12,
        81.06,
        85.18,
        88.95,
        91.38,
        92.1,
    ]:
        u = clock(0.69)
        f = band(len(u), 319, 1308) + 0.41 * band(len(u), 1137, 4633)
        put(
            y,
            sec,
            trim(f * soft(u, 0, 0.093) * np.exp(-7 * u), 0.032, 0.24),
            rng.uniform(-0.65, 0.65),
            0.0031 + 0.0013 * np.cos(sec * 3.2),
        )
    room = stereo()

    def click(at, f, pan, level):
        u = clock(0.38)
        x = (
            np.sin(tau * (f * u - 0.11 * np.cos(137 * u)))
            + 0.67 * np.sin(tau * 1.48 * f * u)
            + 0.38 * band(len(u), 160, 2750)
        ) * np.exp(-32 * u)
        x += 0.55 * band(len(u), 935, 4936) * np.exp(-82 * u)
        put(room, at, trim(x, 0.00155, 0.034), pan, level)

    for at, f in [
        (13.15, 852),
        (13.26, 1391),
        (13.89, 552),
        (16.3, 337),
        (16.52, 440),
        (16.72, 531),
        (17.08, 312),
        (18.4, 366),
        (18.73, 560),
        (19.25, 381),
        (19.37, 620),
        (19.56, 487),
        (19.69, 408),
        (20.08, 442),
        (20.33, 705),
        (20.47, 312),
        (20.6, 555),
        (20.83, 413),
        (21.18, 565),
        (22.44, 199),
        (24.86, 510),
        (27.86, 678),
        (30.54, 505),
        (69.89, 461),
        (70.12, 357),
        (70.21, 663),
        (70.31, 372),
        (70.39, 309),
        (70.63, 571),
        (70.77, 1108),
        (71.41, 327),
        (72.21, 219),
        (79.54, 491),
        (81.47, 139),
        (81.51, 264),
        (91.6, 281),
        (91.69, 145),
    ]:
        click(at, f, -0.27, 0.022 if at in (22.44, 72.21, 81.47, 91.6) else 0.011)
        click(at + 0.056, f * 1.29, -0.21, 0.005)
    # Page turns, paper on a clipboard, and a slip of the tuning wrench.
    for at, pan in [
        (12.82, 0.37),
        (30.75, 0.07),
        (32.69, -0.22),
        (37.66, 0.36),
        (42.32, 0.39),
        (47.46, 0.33),
        (68.69, -0.29),
        (72.53, 0.16),
        (73.12, -0.39),
        (73.76, 0.32),
        (74.22, 0.18),
        (75.04, -0.06),
        (81.06, 0.55),
    ]:
        u = clock(0.52)
        paper = band(len(u), 400, 1109) * 0.6 + band(len(u), 1220, 5602) * 0.25
        x = paper * curve(
            u, (0, 0), (0.091, 0.79), (0.136, 0.41), (0.160, 0.90), (0.23, 0.06), (0.32, 0.25), (0.5, 0)
        )
        put(room, at, trim(x), pan, 0.010)
    # A few small footsteps crunching to a halt next to the chair.
    for i, at in enumerate([42.55, 42.92, 43.21, 43.59, 44.28, 45.1, 57.94, 67.17, 67.59]):
        u = clock(0.41)
        x = (
            band(len(u), 56, 245) * 0.8
            + band(len(u), 595, 2530) * 0.34
            + band(len(u), 1290, 6320) * 0.21
        )
        x *= np.exp(-12 * u) * (0.71 + 0.29 * np.sin(122 * u))
        put(y, at, trim(x, 0.02, 0.15), -0.74 + min(i * 0.10, 0.61), 0.035 if i < 6 else 0.019)
    for at in [49.62, 49.92, 75.01, 75.91]:
        click(at, 151, 0.35, 0.034)
        click(at + 0.061, 448, 0.35, 0.021)
        click(at + 0.174, 187, 0.35, 0.018)
        for n, k in enumerate([996, 1578, 2673, 3095]):
            u = clock(0.64)
            put(
                room,
                at + 0.057,
                trim(0.76 * np.sin(tau * k * u) * np.exp(-(8 + n) * u), 0.0014, 0.14),
                0.31,
                0.007 * (1 - 0.19 * n),
            )
    # Real movement in the spring reveal, from latch through the swing to the stop.
    u = clock(1.05)
    hinge = (
        np.sin(tau * (384 * u + 49 * u * u + 1.8 * np.sin(u * 7)))
        + 0.61 * np.sin(tau * 771 * u)
        + 0.69 * band(len(u), 382, 1689)
    )
    put(room, 75.18, trim(hinge, 0.19, 0.52), 0.28, 0.0062)
    put(y, 75.28, trim(band(len(u), 88, 580), 0.18, 0.52), -0.17, 0.009)
    applause = stereo()
    audience(applause, 41.8, 30, 2.75, -0.39)
    audience(applause, 76.75, 28, 3.18, 0.29)
    applause = hall(applause, 1.69, 0.038, 3650, 0.81)
    outside = soft(t, 42.17, 42.64) * soft(t, 48.0, 46.0)
    for k in range(2):
        muffled = filter_(applause[:, k], 68, 675, 3)
        y[:, k] += applause[:, k] * (1 - outside) * 0.82 + muffled * outside * 0.81
        y[:, k] += curve(
            t, (0, 0), (79, 0), (79.69, 0.0034), (87, 0.0021), (93.06, 0.001), (94, 0)
        ) * band(FRAMES, 187, 878)
    return y + hall(room, 0.79, 0.021, 4130, 0.22)


def master():
    stems = {"voices": dialogue(), "foley": effects(), "music": music()}
    y = sum(stems.values())
    for k in range(2):
        y[:, k] = trim(filter_(y[:, k], 31), 0.12, 0.56)
    raw = WORK / "source.wav"
    sf.write(raw, y, SR, subtype="FLOAT")
    log = subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-i",
            str(raw),
            "-af",
            "loudnorm=I=-16:TP=-1.5:LRA=15:print_format=json",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stderr
    stats = json.loads(log[log.rindex("{") : log.rindex("}") + 1])
    y *= 10 ** ((-16 - float(stats["input_i"])) / 20)
    hot = abs(y) > 0.655
    y[hot] = np.sign(y[hot]) * (0.655 + 0.16 * np.tanh((abs(y[hot]) - 0.655) / 0.16))
    print("Source LUFS", stats["input_i"], "peak control %", float(hot.mean() * 100))
    for name, x in stems.items():
        print(name, round(20 * np.log10(np.mean(x**2) ** 0.5), 2))
    sf.write(WORK / "master.wav", y, SR, subtype="PCM_24")


if __name__ == "__main__":
    master()
