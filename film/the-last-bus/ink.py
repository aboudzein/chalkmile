"""Drawing board for The Last Bus. All coordinates are in a 1600 by 800 frame."""

import os
from contextlib import contextmanager
from functools import lru_cache
from itertools import pairwise
from math import exp
from pathlib import Path as File

import numpy as np
import skia as sk
from fontTools.pens.basePen import BasePen
from fontTools.svgLib.path import parse_path

ROOT = File(__file__).resolve().parent
CACHE = File(os.environ.get("FILM_CACHE", ROOT.parents[1] / ".local" / "film-cache")).resolve()
CACHE.mkdir(exist_ok=True, parents=True)
W, H = 1600, 800
FPS = 24
c = None
AA = True


def bound(x, a=0, b=1):
    return min(b, max(a, x))


def ramp(x, a=0, b=1):
    return bound((x - a) / (b - a))


def smooth(x, a=0, b=1):
    x = ramp(x, a, b)
    return x * x * (3 - 2 * x)


def mix(a, b, t):
    return a + (b - a) * t


def ease(t, a, b, u, v):
    return mix(u, v, smooth(t, a, b))


def anim(t, *keys):
    # Keys are (absolute second, value).
    if t <= keys[0][0]:
        return keys[0][1]
    for (a, u), (b, v) in pairwise(keys):
        if t < b:
            return ease(t, a, b, u, v)
    return keys[-1][1]


def pulse(t, a, b, c_, d):
    return smooth(t, a, b) * (1 - smooth(t, c_, d))


def bell(t, mid, width):
    return exp(-(((t - mid) / width) ** 2))


def blink(t, *beats):
    return 1 - max((pulse(t, f - 0.084, f, f + 0.036, f + 0.178) for f in beats), default=0)


class Pen(BasePen):
    def __init__(self):
        super().__init__(None)
        self.obj = sk.Path()

    def _moveTo(self, a):
        self.obj.moveTo(*a)

    def _lineTo(self, a):
        self.obj.lineTo(*a)

    def _curveToOne(self, a, b, d):
        self.obj.cubicTo(*a, *b, *d)

    def _qCurveToOne(self, a, b):
        self.obj.quadTo(*a, *b)

    def _closePath(self):
        self.obj.close()


@lru_cache(2048)
def path(s):
    g = Pen()
    parse_path(s, g)
    return g.obj


def pp(s):
    return path(s) if isinstance(s, str) else s


def poly(pts, close=True):
    p = sk.Path()
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    if close:
        p.close()
    return p


@lru_cache(1024)
def rgb(x):
    if type(x) == int:
        return x
    q = x.lstrip("#")
    if len(q) == 6:
        return 0xFF000000 | int(q, 16)
    if len(q) == 3:
        return 0xFF000000 | int("".join(i + i for i in q), 16)
    if len(q) == 8:
        return (int(q[-2:], 16) << 24) | int(q[:-2], 16)
    raise ValueError(x)


def opacity(color, a):
    return (rgb(color) & 0xFFFFFF) | (round(255 * bound(a)) << 24)


def lg(x, y, X, Y, *colors, stops=None):
    return sk.GradientShader.MakeLinear([(x, y), (X, Y)], list(map(rgb, colors)), stops)


def radial(x, y, r, *colors, stops=None):
    return sk.GradientShader.MakeRadial((x, y), r, list(map(rgb, colors)), stops)


@lru_cache(100)
def blur_filter(radius):
    return sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, radius, True)


def brush(col, w=0, a=1, blur=0, mode=None):
    p = sk.Paint(AntiAlias=AA)
    if isinstance(col, sk.Shader):
        p.setShader(col)
    else:
        p.setColor(rgb(col))
    if w:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeCap(sk.Paint.kRound_Cap)
        p.setStrokeJoin(sk.Paint.kRound_Join)
    if a != 1:
        p.setAlphaf(p.getAlphaf() * bound(a))
    if blur > 0:
        p.setMaskFilter(blur_filter(blur))
    if mode is not None:
        p.setBlendMode(mode)
    return p


def fill(s, col, a=1, blur=0):
    c.drawPath(pp(s), brush(col, a=a, blur=blur))


def stroke(s, col, w=1, a=1, blur=0):
    c.drawPath(pp(s), brush(col, w, a, blur))


def shape(s, col, edge="162435", w=1.2):
    fill(s, col)
    if w:
        stroke(s, edge, w)


def rect(x, y, w, h, col, a=1, r=0, blur=0):
    rr = sk.Rect.MakeXYWH(x, y, w, h)
    p = brush(col, a=a, blur=blur)
    if r:
        c.drawRoundRect(rr, r, r, p)
    else:
        c.drawRect(rr, p)


def outline(x, y, w, h, col, wide=1, a=1, r=0):
    c.drawRoundRect(sk.Rect.MakeXYWH(x, y, w, h), r, r, brush(col, wide, a))


def oval(x, y, rx, ry, col, a=1, blur=0):
    if rx > 0 and ry > 0:
        c.drawOval(sk.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), brush(col, a=a, blur=blur))


def ring(x, y, rx, ry, col, w=1, a=1):
    c.drawOval(sk.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), brush(col, w, a))


def line(x, y, X, Y, col, w=1, a=1, blur=0):
    c.drawLine(x, y, X, Y, brush(col, w, a, blur))


def glow(x, y, r, col, a=1, ry=None, mode=sk.BlendMode.kScreen):
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    if ry is not None:
        c.scale(1, ry / r)
    p = brush(
        radial(
            0,
            0,
            r,
            opacity(col, 1),
            opacity(col, 0.36),
            opacity(col, 0.07),
            opacity(col, 0),
            stops=[0, 0.34, 0.69, 1],
        ),
        a=a,
        mode=mode,
    )
    c.drawCircle(0, 0, r, p)
    c.restore()


def star(x, y, r, col="ffcb89", a=0.8):
    glow(x, y, r, col, a)
    glow(x, y, r * 2.2, col, a * 0.47, r * 0.076)
    oval(x, y, r * 0.082, r * 0.08, "fff8cc", a)


def setcanvas(cv):
    global c
    c = cv


@contextmanager
def group(x=0, y=0, s=1, angle=0, sy=None, pivot=None):
    c.save()
    c.translate(x, y)
    if angle:
        c.rotate(angle)
    if s != 1 or sy is not None:
        c.scale(s, s if sy is None else sy)
    if pivot:
        c.translate(-pivot[0], -pivot[1])
    try:
        yield
    finally:
        c.restore()


@contextmanager
def camera(cx=800, cy=400, zoom=1, angle=0):
    with group(800, 400, zoom, angle, pivot=(cx, cy)):
        yield


@contextmanager
def clip(s):
    c.save()
    if type(s) == tuple:
        c.clipRect(sk.Rect.MakeXYWH(*s), doAntiAlias=True)
    else:
        c.clipPath(pp(s), doAntiAlias=True)
    try:
        yield
    finally:
        c.restore()


@contextmanager
def layer(a=1, blur=0):
    p = sk.Paint(Alphaf=bound(a))
    if blur:
        p.setImageFilter(sk.ImageFilters.Blur(blur, blur))
    c.saveLayer(None, p)
    try:
        yield
    finally:
        c.restore()


def bitmap(im, x=0, y=0, w=1600, h=800, a=1):
    c.drawImageRect(
        im,
        sk.Rect.MakeXYWH(x, y, w, h),
        sk.SamplingOptions(sk.FilterMode.kLinear),
        sk.Paint(Alphaf=bound(a)),
    )


@lru_cache(14)
def still(draw, args=(), w=1920, h=960):
    orig = c
    surface = sk.Surface(w, h)
    setcanvas(surface.getCanvas())
    c.clear(sk.ColorTRANSPARENT)
    c.scale(w / 1600, h / 800)
    draw(*args)
    setcanvas(orig)
    return surface.makeImageSnapshot()


def setpiece(draw, *args, offset=0, oy=0, scale=1, a=1):
    im = still(draw, args)
    bitmap(im, offset, oy, 1600 * scale, 800 * scale, a)


@lru_cache(38)
def font(name, size, weight):
    family = {
        "book": "Baskerville",
        "serif": "Georgia",
        "sans": "Avenir Next",
        "mono": "Menlo",
        "narrow": "Avenir Next Condensed",
        "text": "Helvetica Neue",
        "display": "Hoefler Text",
    }.get(name, name)
    face = sk.FontMgr.RefDefault().matchFamilyStyle(
        family, sk.FontStyle(weight, 5, sk.FontStyle.kUpright_Slant)
    )
    f = sk.Font(face, size)
    f.setEdging(sk.Font.Edging.kAntiAlias)
    f.setSubpixel(True)
    f.setHinting(sk.FontHinting.kNone)
    return f


def text(txt, x, y, size, col="fff", name="sans", weight=500, align="left", tracking=0, a=1, blur=0):
    if not txt or a <= 0:
        return
    txt = str(txt)
    f = font(name, size, weight)
    p = brush(col, a=a, blur=blur)
    width = (
        f.measureText(txt)
        if not tracking
        else sum(f.measureText(ch) for ch in txt) + tracking * (len(txt) - 1)
    )
    x -= width * {"left": 0, "center": 0.5, "right": 1}[align]
    if not tracking:
        c.drawString(txt, x, y, f, p)
    else:
        for ch in txt:
            c.drawString(ch, x, y, f, p)
            x += f.measureText(ch) + tracking
    return width


def north(x, y, r, col="ffde8a"):
    with group(x, y, r / 30):
        fill("M0-30 Q3-6 26 0Q3 5 0 30Q-4 5-26 0Q-4-6 0-30Z", col)


@lru_cache(6)
def texture(seed):
    rng = np.random.default_rng(seed)
    small = (rng.standard_normal((320, 480)) * 32 + 127).clip(0, 255).astype(np.uint8)
    raw = np.zeros((320, 480, 4), np.uint8)
    raw[:, :, :3] = small[:, :, None]
    raw[:, :, 3] = 255
    return sk.Image.fromarray(raw, colorType=sk.ColorType.kRGBA_8888_ColorType)


def finish(t, grain=0.125):
    # A little silver texture; no strobing or artificial camera shake.
    rect(
        0,
        0,
        W,
        H,
        radial(
            820, 370, 1040, "030b1900", "05091900", "05091925", "010713ab", stops=[0, 0.44, 0.75, 1]
        ),
    )
    tex = texture(int(t * 12) % 6)
    p = sk.Paint(Alphaf=grain)
    p.setBlendMode(sk.BlendMode.kSoftLight)
    shader = tex.makeShader(
        sk.TileMode.kRepeat,
        sk.TileMode.kRepeat,
        sk.SamplingOptions(sk.FilterMode.kLinear),
        sk.Matrix.Scale(1.3, 1.3),
    )
    p.setShader(shader)
    c.drawPaint(p)


def canvas(width=1600):
    surf = sk.Surface(width, width // 2)
    setcanvas(surf.getCanvas())
    c.clear(rgb("081624"))
    c.scale(width / 1600, width / 1600)
    return surf
