"""Build the two Northstar shorts, their combined web edit, key art and caption tracks."""

import argparse
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from math import ceil
from pathlib import Path

import skia as sk

from cut import SHOTS, frame
from dialogue import BREAK, CHAPTERS, LENGTH, captions, transcript
from ink import CACHE, FPS, ROOT, canvas

PARTS = CACHE / "parts"
PUBLIC = ROOT.parents[1] / "public" / "films"
FRAMES = round(FPS * LENGTH)
PARTS.mkdir(exist_ok=True, parents=True)
PUBLIC.mkdir(exist_ok=True, parents=True)


def ff(*args, **opts):
    return subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-y", *map(str, args)],
        check=True,
        **opts,
    )


cuts = [ceil(t * FPS) for t, _ in SHOTS] + [FRAMES]


def shoot(idx, width, *, shots=SHOTS, cuts=cuts, draw=frame, parts=PARTS):
    import ink

    first, last = cuts[idx : idx + 2]
    dest = parts / f"{width}-{idx:02}.mov"
    partial = dest.with_suffix(".temp.mov")
    surf = canvas(width)
    # Discover the native 32-bit surface layout (BGRA on some Skia builds).
    ink.c.clear(sk.ColorRED)
    fmt = "rgba" if surf.makeImageSnapshot().tobytes()[0] == 255 else "bgra"
    st = time.monotonic()
    enc = subprocess.Popen(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-pix_fmt",
            fmt,
            "-s",
            f"{width}x{width // 2}",
            "-r",
            str(FPS),
            "-i",
            "-",
            "-an",
            "-c:v",
            "libx264rgb",
            "-preset",
            "ultrafast",
            "-crf",
            "0",
            "-pix_fmt",
            "rgb24",
            "-threads",
            "2",
            "-video_track_timescale",
            "24000",
            str(partial),
        ],
        stdin=subprocess.PIPE,
    )
    try:
        for i in range(first, last):
            ink.c.clear(ink.rgb("081624"))
            draw(i / FPS)
            enc.stdin.write(surf.makeImageSnapshot().tobytes())
    finally:
        enc.stdin.close()
        code = enc.wait()
    if code:
        raise RuntimeError(f"Could not encode shot {idx}")
    partial.replace(dest)
    print(
        f"{idx:02}  {shots[idx][1].__name__:15} {last - first:3} frames in {time.monotonic() - st:.2f}s",
        flush=True,
    )


def all_shots(width, jobs, ids):
    def run(i):
        subprocess.run(
            [sys.executable, str(ROOT / "render.py"), "--width", str(width), "--part", str(i)],
            check=True,
        )

    with ThreadPoolExecutor(jobs) as runner:
        list(runner.map(run, ids or range(len(SHOTS))))


def pack(width, crf, master=False, mobile=False, chapter=None):
    title, start, stop = chapter or ("The Last Bus & On Call", 0, LENGTH)
    # Each film is made from its own original frames and PCM. Never splice
    # the compressed output or reuse a frame from a neighbouring chapter.
    indices = [i for i in range(len(SHOTS)) if start * FPS <= cuts[i] < stop * FPS]
    if cuts[indices[0]] != round(start * FPS) or cuts[indices[-1] + 1] != round(stop * FPS):
        raise ValueError("Chapters must start and end on shot boundaries.")
    pieces = PARTS / "sequence.txt"
    pieces.write_text("".join(f"file '{width}-{i:02d}.mov'\n" for i in indices))
    captions(CACHE, start, stop)
    transcript()
    track = "the-last-bus.en.vtt"
    # mov_text for file players. Web browsers get an external WebVTT track.
    filters = f"setpts=N/({FPS}*TB),scale=out_color_matrix=bt709,format=yuv420p"
    if not master:
        web_width = min(width, 1152 if mobile else 1600)
        filters = (
            filters.replace("scale=out", f"scale=w={web_width}:h=-2:out") + ",hqdn3d=1.8:1.5:2.9:2.4"
        )
    ff(
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        pieces,
        "-ss",
        start,
        "-t",
        stop - start,
        "-i",
        CACHE / "master.wav",
        "-i",
        CACHE / "the-last-bus.en.srt",
        "-map",
        "0:v",
        "-map",
        "1:a",
        *(["-map", "2:s"] if master else []),
        "-c:v",
        "libx264",
        "-preset",
        "slow",
        "-crf",
        crf,
        "-threads",
        "9",
        "-vf",
        filters,
        "-r",
        FPS,
        "-color_primaries",
        "bt709",
        "-colorspace",
        "bt709",
        "-color_trc",
        "bt709",
        "-g",
        48,
        *([] if chapter else ["-force_key_frames", BREAK]),
        "-c:a",
        "aac",
        "-b:a",
        "128k" if mobile else "192k",
        "-c:s",
        "mov_text",
        "-metadata:s:s:0",
        "language=eng",
        "-disposition:s:0",
        "0",
        "-metadata:s:a:0",
        "language=eng",
        "-metadata",
        "title=" + title,
        "-metadata",
        "artist=Chalkmile",
        "-movflags",
        "+faststart",
        CACHE / "reel.mp4",
    )
    if master:
        master.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(CACHE / "reel.mp4", master)
        shutil.copyfile(CACHE / "the-last-bus.en.srt", master.with_suffix(".en.srt"))
        print("Delivered", master, flush=True)
        return
    filename = "the-last-bus-mobile.mp4" if mobile else "the-last-bus.mp4"
    for src, name in [(CACHE / "reel.mp4", filename), (CACHE / track, track)]:
        incoming = PUBLIC / ("." + name)
        shutil.copyfile(src, incoming)
        incoming.replace(PUBLIC / name)
    print("Delivered", PUBLIC / filename)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--width", type=int, default=1920, help="Source width in pixels, divisible by four")
    p.add_argument("--part", type=int, help=argparse.SUPPRESS)
    p.add_argument("--jobs", type=int, default=4, help="Number of parallel shot renders")
    p.add_argument("--shots", nargs="+", type=int, help="Zero-based shot numbers to redraw")
    stage = p.add_mutually_exclusive_group()
    stage.add_argument("--picture", action="store_true", help="Draw lossless shots only")
    stage.add_argument(
        "--pack", action="store_true", help="Encode from previously rendered shots and sound"
    )
    p.add_argument("--crf", type=int, help="x264 quality on the master or desktop file")
    target = p.add_mutually_exclusive_group()
    target.add_argument(
        "--master", type=Path, help="Write a full-size MP4 and SRT to this path instead of web files"
    )
    target.add_argument(
        "--chapters",
        type=Path,
        help="Write a separate full-size MP4 and SRT for each film in this directory",
    )
    target.add_argument("--mobile-only", action="store_true", help="Only encode the smaller web file")
    a = p.parse_args()
    if a.width < 4 or a.width % 4 or a.jobs < 1:
        p.error("Select a positive width divisible by four and at least one job.")
    if a.crf is not None and not 0 <= a.crf <= 51:
        p.error("CRF must be between 0 and 51.")
    if a.shots and a.pack:
        p.error("Use --shots with --picture, or omit --pack to redraw and encode.")
    if any(i not in range(len(SHOTS)) for i in ([a.part] if a.part is not None else a.shots or [])):
        p.error(f"Shot numbers range from 0 through {len(SHOTS) - 1}.")
    if a.shots:
        a.shots = sorted(set(a.shots))
    if a.part is not None:
        shoot(a.part, a.width)
    else:
        if not a.pack:
            all_shots(a.width, a.jobs, a.shots)
        if not a.picture:
            if not a.pack:
                subprocess.run([sys.executable, str(ROOT / "mix.py")], check=True)
                subprocess.run([sys.executable, str(ROOT / "poster.py")], check=True)
            required = [PARTS / f"{a.width}-{i:02}.mov" for i in range(len(SHOTS))] + [
                CACHE / "master.wav"
            ]
            if any(not path.is_file() for path in required):
                p.error(
                    "The cache is incomplete. Run python render.py once to build all the shots and sound."
                )
            if a.chapters:
                for chapter in CHAPTERS:
                    dest = a.chapters / (chapter[0].replace(" ", "-") + ".mp4")
                    pack(a.width, a.crf if a.crf is not None else 17, dest, chapter=chapter)
            elif not a.mobile_only:
                crf = a.crf if a.crf is not None else (17 if a.master else 20)
                pack(a.width, crf, a.master)
            if not a.master and not a.chapters:
                pack(a.width, 21, mobile=True)
