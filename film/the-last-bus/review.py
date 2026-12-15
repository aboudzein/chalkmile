import sys

import skia as sk
from PIL import Image

from cut import SHOTS, frame
from dialogue import LENGTH
from ink import CACHE, canvas, rect, text


def review(times, out="cuts", size=420, cols=3, draw=frame):
    board = Image.new("RGB", (cols * size, ((len(times) + cols - 1) // cols) * (size // 2 + 1)))
    for n, t in enumerate(times):
        surf = canvas(max(size, 1000))
        draw(t)
        rect(0, 0, 102, 51, "020508", 0.8)
        text(f"{t:05.2f}", 3, 36, 31, "fff", "mono")
        im = surf.makeImageSnapshot()
        thumb = Image.frombytes(
            "RGBA",
            (im.width(), im.height()),
            im.tobytes(),
            "raw",
            "RGBA" if im.colorType() == sk.ColorType.kRGBA_8888_ColorType else "BGRA",
        ).resize((size, size // 2), Image.Resampling.LANCZOS)
        board.paste(thumb, (n % cols * size, n // cols * (size // 2 + 1)))
    board.save(CACHE / (out + ".png"))


if __name__ == "__main__":
    review(
        list(map(float, sys.argv[1:]))
        if len(sys.argv) > 1
        else [(t + b) / 2 for (t, f), b in zip(SHOTS, [s[0] for s in SHOTS[1:]] + [LENGTH])],
    )
