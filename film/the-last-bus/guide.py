"""Sound, cues and encoding for the optional, local-only illustrated debrief."""

import json
import subprocess
from pathlib import Path

import numpy as np
import skia as sk
import soundfile as sf
from scipy.ndimage import uniform_filter1d
from scipy.signal import resample_poly

import mix
from dialogue import GUIDE, SR, timecode
from ink import CACHE, FPS, ROOT, canvas

# Each track begins with a small breath, so cut to the new idea just before the voice.
CUES = (0, 6.875, 15.125, 23.25, 31.375, 39.5, 48.75, 55.75, 62.75, 71.75, 80, 88.25)
DURATION = 95.5
CHAPTERS = (
    "Nadia’s question",
    "Three beds in three buildings",
    "RAG and the room records",
    "X04 · The question as an arrow",
    "X04 · What a perfect score means",
    "X04 · Where 0.96 comes from",
    "A03 · Raising the cutoff",
    "FN05 · The second replay",
    "D01 · A claim the record cannot support",
    "T04 · A hundred requests",
    "T04 · Which denominator?",
    "P06 · Fifteen reviews",
)
OUTPUT = ROOT.parents[2] / "output" / "chalkmile" / "The-Math-Behind-The-Last-Bus.mp4"
# Cue times are local to each shot. The guide uses two lines from the first film.
LINES = (
    (
        (0.08, 3.84, "Nadia: Your message said you had three beds."),
        (4, 6.79, "Nadia: In three different buildings, Maya."),
    ),
    (
        (0.36, 2.57, "One plus one plus one is three."),
        (2.65, 5.23, "But how many free beds are in any one room?"),
        (5.27, 8.03, "Just one. Nadia needs three together."),
    ),
    (
        (0.28, 2.04, "Tonight, one room fits."),
        (2.12, 6.34, "In a replay, the AI searches the records\nbefore writing its reply."),
        (6.46, 7.98, "Which one comes first?"),
    ),
    (
        (0.28, 2.26, "Picture the question as an arrow."),
        (2.39, 5.46, "The old room list points exactly the same way."),
        (5.59, 7.93, "The newer hold is at a slight angle."),
    ),
    (
        (0.28, 3.93, "Cosine similarity measures how closely\nthey line up."),
        (4.04, 7.87, "A perfect score tells you nothing\nabout which record is current."),
    ),
    (
        (0.25, 3.5, "For the hold, multiply the matching numbers and add."),
        (3.61, 5.02, "That’s 24."),
        (5.14, 8.99, "Divide by both arrow lengths, and you get 0.96."),
    ),
    (
        (0.27, 1.89, "Try a stricter cutoff."),
        (1.98, 4.75, "At 0.99, the warning disappears."),
        (4.86, 6.86, "Only the old list gets through."),
    ),
    (
        (0.25, 2, "So we removed the old list."),
        (2.12, 5.05, "The assistant still said, “Go ahead and board.”"),
        (5.17, 6.89, "Look at the record it cited."),
    ),
    (
        (0.27, 2.72, "Held for… whom? It’s blank."),
        (2.82, 4.51, "A hold isn’t a booking."),
        (4.64, 8.82, "The night desk has to confirm all three\nof them, in that room, at that time."),
    ),
    (
        (0.3, 2.42, "Now try a hundred requests."),
        (2.52, 4.74, "The fast assistant gets eight wrong."),
        (4.85, 8.01, "The cautious one asks for twenty-three reviews."),
    ),
    (
        (0.26, 2.55, "Count only the questions they answered."),
        (2.68, 5.72, "That’s eight mistakes in 96 replies,"),
        (5.79, 7.97, "versus one in 77."),
    ),
    (
        (0.27, 3.15, "But your team has time for fifteen reviews."),
        (3.24, 5.84, "Which requests would you send to a person?"),
    ),
)


def captions():
    entries = []
    last = 0
    for t, cues in zip(CUES, LINES, strict=True):
        for start, stop, line in cues:
            assert last <= t + start < t + stop <= DURATION
            last = t + stop
            entries.append(
                f"{len(entries) + 1}\n{timecode(t + start, ',')} --> {timecode(t + stop, ',')}\n{line}\n\n"
            )
    return "".join(entries)


def sound(dest):
    """Keep the film's original rain and actors, then bring the diagram narration forward."""
    n = round(SR * DURATION)
    voice, rate = sf.read(ROOT / "takes" / "guide.flac")
    assert rate == 24000 and len(voice) == DURATION * rate
    voice = mix.filter_(resample_poly(voice, 2, 1), 70, 10600)
    rms = np.sqrt(np.maximum(1e-12, uniform_filter1d(voice * voice, int(0.085 * SR))))
    voice *= 0.1 / np.percentile(rms, 85)
    rms /= np.percentile(rms, 85)
    voice *= np.clip(np.maximum(0.27, rms) ** (-0.27), 0.56, 1.38)
    y = np.zeros((n, 2), dtype="float32")
    mix.put(y, 0, 0.56 * np.tanh(voice / 0.56))
    y = mix.hall(y, 0.42, 0.017, 4400, 0.032)
    # Reuse the actual performance from the call, including the silence between lines.
    cut = round(6.90 * SR)
    y[:cut] += mix.performance(GUIDE)[31 * SR : 31 * SR + cut]
    t = mix.timeline(n)

    def pad(track):
        return np.pad(track[:n], ((0, max(0, n - len(track))), (0, 0)))

    ambience = pad(mix.rain())
    y += (
        ambience
        * mix.curve(
            t, (0, 0.93), (6.3, 0.96), (8, 0.35), (21, 0.26), (23, 0.09), (72, 0.09), (77, 0.01)
        )[:, None]
    )
    y += (
        pad(mix.score())
        * mix.curve(
            t,
            (0, 0.78),
            (7, 0.88),
            (11, 0.76),
            (16, 0.74),
            (19, 0.45),
            (27, 0.62),
            (38, 0.79),
            (55, 0.60),
            (66, 0.5),
            (72, 0.72),
        )[:, None]
    )
    # Little echoes of the original piano accompany the three lit windows and the final question.
    for sec, key, vel, pan in [
        (7.30, 57, 0.66, -0.32),
        (7.98, 60, 0.66, -0.17),
        (8.61, 64, 0.67, 0.05),
        (43.02, 50, 0.51, 0.2),
        (71.42, 50, 0.55, -0.08),
        (72.02, 57, 0.44, 0.11),
        (73.12, 65, 0.62, -0.1),
        (74.7, 62, 0.48, 0.19),
        (88.85, 50, 0.66, -0.19),
        (89.04, 57, 0.57, 0.11),
        (90.77, 65, 0.56, -0.17),
        (91.84, 64, 0.43, -0.05),
        (92.91, 62, 0.54, 0.14),
    ]:
        mix.put(y, sec, mix.felt(key, vel, 3.95), pan)
    y *= (mix.soft(t, 0, 0.10) * mix.soft(t, DURATION - 0.04, DURATION - 1.43))[:, None]
    sf.write(dest, y, SR, subtype="FLOAT")
    report = subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-hide_banner",
            "-i",
            dest,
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
    stats = json.loads(report[report.rindex("{") : report.rindex("}") + 1])
    y *= 10 ** ((-16 - float(stats["input_i"])) / 20)
    peaks = abs(y) > 0.65
    y[peaks] = np.sign(y[peaks]) * (0.65 + 0.146 * np.tanh((abs(y[peaks]) - 0.65) / 0.146))
    sf.write(dest, y, SR, subtype="PCM_24")
    print("Guide ready", stats["input_i"], "LUFS before adjustment", flush=True)


def render(draw, dest=OUTPUT):
    dest = Path(dest).resolve()
    dest.parent.mkdir(exist_ok=True, parents=True)
    wav = CACHE / "math-guide.wav"
    if not wav.is_file() or wav.stat().st_mtime < max(
        p.stat().st_mtime
        for p in (
            ROOT / "takes" / "guide.flac",
            ROOT / "takes" / "nad.flac",
            ROOT / "guide.py",
            ROOT / "mix.py",
            ROOT / "dialogue.py",
        )
    ):
        sound(wav)
    srt = dest.with_suffix(".en.srt")
    srt.write_text(captions())
    meta = CACHE / "guide-chapters.txt"
    meta.write_text(
        ";FFMETADATA1\n"
        + "".join(
            f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(a * 1000)}\nEND={round(b * 1000)}\ntitle={name}\n"
            for a, b, name in zip(CUES, (*CUES[1:], DURATION), CHAPTERS, strict=True)
        )
    )
    surface = canvas(1600)
    fmt = (
        "rgba"
        if surface.makeImageSnapshot().colorType() == sk.ColorType.kRGBA_8888_ColorType
        else "bgra"
    )
    out = dest.with_suffix(".tmp.mp4")
    args = [
        "ffmpeg",
        "-nostdin",
        "-v",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        fmt,
        "-s",
        "1600x800",
        "-r",
        str(FPS),
        "-i",
        "-",
        "-i",
        wav,
        "-i",
        srt,
        "-f",
        "ffmetadata",
        "-i",
        meta,
        "-map_chapters",
        "3",
        "-map",
        "0:v",
        "-map",
        "1:a",
        "-map",
        "2:s",
        "-c:v",
        "libx264",
        "-threads",
        "6",
        "-crf",
        "17",
        "-preset",
        "medium",
        "-vf",
        "scale=out_color_matrix=bt709,format=yuv420p",
        "-colorspace",
        "bt709",
        "-color_trc",
        "bt709",
        "-color_primaries",
        "bt709",
        "-g",
        "48",
        "-force_key_frames",
        "chapters",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-c:s",
        "mov_text",
        "-metadata:s:s:0",
        "language=eng",
        "-disposition:s:0",
        "0",
        "-metadata:s:a:0",
        "language=eng",
        "-metadata",
        "title=The Math Behind The Last Bus",
        "-metadata",
        "artist=Chalkmile",
        "-movflags",
        "+faststart",
        out,
    ]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as enc:
        for i in range(round(DURATION * FPS)):
            draw(i / FPS)
            enc.stdin.write(surface.makeImageSnapshot().tobytes())
            if i % (10 * FPS) == 0:
                print(f"{i // FPS}s", flush=True)
        enc.stdin.close()
        if enc.wait():
            raise RuntimeError("FFmpeg could not encode the guide.")
    out.replace(dest)
    print("Wrote", dest)


if __name__ == "__main__":
    sound(CACHE / "math-guide.wav")
