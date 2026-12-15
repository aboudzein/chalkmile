import importlib
import sys

import skia as sk

from ink import CACHE, canvas, finish


def save_still(draw, t, title="preview", width=1200, **kw):
    surf = canvas(width)
    draw(t, **kw)
    finish(t)
    surf.makeImageSnapshot().save(str(CACHE / (title + ".png")), sk.kPNG)


if __name__ == "__main__":
    for spec in sys.argv[1:]:
        fn, time, title = spec.split(":")
        mod, f = fn.split(".")
        save_still(getattr(importlib.import_module(mod), f), float(time), title)
