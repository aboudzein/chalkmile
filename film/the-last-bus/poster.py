"""Key art, cast portraits and case-file illustrations for the local player."""

import skia as sk
from PIL import Image

import ink
from ink import (
    CACHE,
    H,
    W,
    camera,
    canvas,
    finish,
    glow,
    group,
    lg,
    rect,
)
from people import adult, sami
from rain import office, rain, waiting_room
from render import PUBLIC
from shift import poster as on_call_poster
from street import street
from team import colleague


def poster(t=6.8):
    with camera(731, 386, 1.26):
        waiting_room(t, 0.46)
    glow(967, 249, 384, "ffbe65", 0.41)
    glow(1608, 241, 462, "ffb755", 0.74)
    with group(796, 133, 0.792):
        adult(t, False, 0.01, 0.49, 1, (0.67, 0.54), 0.73, 0.78, 9, 0.21, 0)
    with group(1471, 318, -0.712, sy=0.712):
        sami(t, 0, 0.18, 1, (0.88, -0.85), 0.55, 0.82, -14, 0.74)
    glow(1148, 36, 335, "ffb249", 0.37)
    glow(64, 483, 254, "285874", 0.23)
    rect(0, 0, 1600, 800, lg(0, 574, 0, 816, "061d3000", "021127ac"))
    rect(
        0,
        0,
        950,
        800,
        lg(0, 355, 899, 355, "071426e3", "0a2033aa", "09223632", "10273800", stops=[0, 0.55, 0.82, 1]),
    )
    rain(t, 98, 0.79, 0.32, 99)
    finish(t, 0.109)


def portrait(who):
    sc = 1.01 if who not in ["mark", "lea"] else 0.91
    if who == "maya":
        with group(481, 79, -0.915, sy=0.915):
            adult(17.31, True, 0, 0.16, 1, (-0.32, -0.22), 0.33, 0.37, -3, -0.7)
    elif who == "nadia":
        with group(109, 51, sc):
            adult(13.48, False, 0.0, 0.28, 1, (0.14, 0.0), 0.57, 0.47, 2, -0.13, 0, False)
    elif who == "mark":
        with group(466, 69, -sc, sy=sc):
            colleague(True)
    elif who == "lea":
        with group(115, 69, sc):
            colleague(False)


def export(surface, name, w=None):
    im = surface.makeImageSnapshot()
    bmp = Image.frombytes(
        "RGBA",
        (im.width(), im.height()),
        im.tobytes(),
        "raw",
        "RGBA" if im.colorType() == sk.ColorType.kRGBA_8888_ColorType else "BGRA",
    )
    if w:
        bmp = bmp.resize((w, round(bmp.height * w / bmp.width)), Image.Resampling.LANCZOS)
    bmp.save(PUBLIC / (name + ".webp"), quality=93, method=6)


def images():
    surface = canvas(2400)
    poster()
    export(surface, "the-last-bus-poster", 2080)
    on_call_poster()
    export(surface, "on-call-poster", 1600)
    for who in ["nadia", "maya", "mark", "lea"]:
        surf = sk.Surface(600, 600)
        ink.setcanvas(surf.getCanvas())
        ink.c.clear(sk.ColorTRANSPARENT)
        portrait(who)
        export(surf, "cast-" + who, 336)
        if who != "nadia":
            # Leave room for the hair and shoulders outside the round avatar crop.
            speaker = sk.Surface(904, 730)
            ink.setcanvas(speaker.getCanvas())
            ink.c.clear(sk.ColorTRANSPARENT)
            with group(164, 60):
                portrait(who)
            export(speaker, "speaker-" + who, 540)
    for scene, fn, t in [("north-pier", street, 9.25), ("office", office, 12)]:
        surf = canvas(1600)
        fn(t)
        finish(t)
        export(surf, scene, 1440)
    surf = canvas(1000)
    rect(0, 0, W, H, "c7dad7")
    with group(0, 150):
        for j, n in enumerate(["maya", "nadia", "lea", "mark"]):
            with group(400 * j, 0, 0.67):
                portrait(n)
    surf.makeImageSnapshot().save(str(CACHE / "casting.png"), sk.kPNG)


if __name__ == "__main__":
    images()
