"""Rebuild the local feature, or explicitly request the two website encodes."""

import argparse
import shutil
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from ink import FPS, ROOT
from render import ff, shoot

from .film import CUTS, SHOTS, frame
from .script import LENGTH, TITLE, WORK, captions, transcript

PARTS = WORK / "parts"
PUBLIC = ROOT.parents[1] / "public" / "films"


def draw(i):
    shoot(i, 1920, shots=SHOTS, cuts=CUTS, parts=PARTS, draw=frame)


def pack(path, width, quality, master=False):
    pieces = PARTS / "sequence.txt"
    files = [PARTS / f"1920-{i:02}.mov" for i in range(len(SHOTS))]
    if not all(p.is_file() for p in files) or not (WORK / "master.wav").is_file():
        raise RuntimeError("Missing shots or sound. Run python -m prologue.render without --pack.")
    pieces.write_text("".join(f"file '{p.name}'\n" for p in files))
    sub = WORK / "play-it-twice.en.srt"
    filters = f"setpts=N/({FPS}*TB),scale=w={width}:h=-2:out_color_matrix=bt709,format=yuv420p"
    if not master:
        filters += ",hqdn3d=1.8:1.5:2.9:2.4"
    path.parent.mkdir(exist_ok=True, parents=True)
    partial = WORK / ("encoding-" + path.name)
    ff(
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        pieces,
        "-i",
        WORK / "master.wav",
        "-i",
        sub,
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
        quality,
        "-threads",
        9,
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
        "-force_key_frames",
        "13,32.958,42.17,69.75,79.4167,93.25",
        "-c:a",
        "aac",
        "-b:a",
        "128k" if width < 1200 else "192k",
        "-c:s",
        "mov_text",
        "-metadata:s:s:0",
        "language=eng",
        "-disposition:s:0",
        "0",
        "-metadata:s:a:0",
        "language=eng",
        "-metadata",
        "title=" + TITLE,
        "-metadata",
        "artist=Chalkmile",
        "-t",
        LENGTH,
        "-movflags",
        "+faststart",
        partial,
    )
    shutil.move(partial, path)
    if master:
        shutil.copyfile(sub, path.with_suffix(".en.srt"))
    else:
        shutil.copyfile(WORK / "play-it-twice.en.vtt", path.with_name("play-it-twice.en.vtt"))
    print("Ready", path, flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--pack", action="store_true", help="Use cached frames and audio")
    p.add_argument("--picture", action="store_true", help="Draw only, no sound or delivery")
    p.add_argument("--shots", type=int, nargs="+", help="Replace only these cached shots (zero-based)")
    p.add_argument("--master", type=Path, help="Destination MP4 and sidecar captions")
    p.add_argument("--web", action="store_true", help="Also encode both website files")
    a = p.parse_args()
    if (a.shots or a.picture) and a.pack:
        p.error("Select cached --pack or redraw, not both.")
    if a.jobs < 1 or any(i not in range(len(SHOTS)) for i in (a.shots or [])):
        p.error("Invalid job count or shot number.")
    PARTS.mkdir(exist_ok=True, parents=True)
    if not a.pack:
        with ProcessPoolExecutor(a.jobs) as ex:
            list(ex.map(draw, sorted(set(a.shots)) if a.shots else range(len(SHOTS))))
        if a.picture:
            return
        from .sound import master

        master()
    captions(WORK)
    transcript()
    if a.master or not a.web:
        pack(a.master or WORK / "Play-It-Twice.mp4", 1920, 17, master=True)
    if a.web:
        from .poster import main as poster

        poster()
        pack(PUBLIC / "play-it-twice.mp4", 1600, 20)
        pack(PUBLIC / "play-it-twice-mobile.mp4", 1152, 21)


if __name__ == "__main__":
    main()
