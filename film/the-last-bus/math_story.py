"""The math behind The Last Bus. An optional worked example, kept out of the learner's story."""

import json
import subprocess
from math import acos, atan2, cos, degrees, hypot, sin

import cut
from guide import CUES, DURATION, render
from ink import (
    ROOT,
    bell,
    fill,
    finish,
    font,
    glow,
    group,
    layer,
    lg,
    line,
    mix,
    north,
    outline,
    oval,
    poly,
    rect,
    ring,
    setpiece,
    shape,
    smooth,
    star,
    stroke,
    text,
)
from rain import rain, ripples, skyline

PAPER = "fff3da"
GOLD = "ffd186"
GREEN = "88e3ce"
PALE = "bed4dc"
BLUE = "90c8eb"
BRICK = "fd9c86"
DARK = "0a1c2a"
EDGE = "527484"


def records():
    """Read the same fictional case file the learner gives their agent."""
    src = ROOT.parents[1] / "supabase" / "functions" / "learn" / "assignments"
    expr = 'import {room,pages,queryVector,pilot} from "./facts.mjs"; console.log(JSON.stringify([room,pages,queryVector,pilot]));'
    data = json.loads(subprocess.check_output(["node", "--input-type=module", "-e", expr], cwd=src))
    room, pages, query, pilot = data
    for ref in pages[:2]:
        vec = ref["vector"]
        product = sum(a * b for a, b in zip(query, vec, strict=True))
        score = product / (hypot(*query) * hypot(*vec))
        if abs(score - ref["score"]) > 1e-7:
            raise ValueError("Illustration and case scores disagree.")
        ref["angle"] = degrees(acos(min(1, score)))
    # Spoken numbers are baked into the recorded narration. Avoid silently drifting out of sync.
    if (
        room["beds"],
        pilot["requests"],
        pilot["capacity"],
        pilot["desks"][0]["wrong"],
        pilot["desks"][1]["referred"],
    ) != (3, 100, 15, 8, 23):
        raise ValueError("Update the spoken numbers and subtitles for the new case.")
    if any(
        sum(d[k] for k in ("correct", "wrong", "referred")) != pilot["requests"] for d in pilot["desks"]
    ):
        raise ValueError("Each test must account for every request.")
    return data


ROOM, PAGES, QUERY, PILOT = records()
OLD, HOLD, DRAFT = PAGES


def label(words, x, y, size=25, col=PALE, alpha=1, align="left", spacing=2.8):
    text(words.upper(), x, y, size, col, "sans", 650, align, spacing, alpha)


def title(words, x, y, size=71, col=PAPER, a=1, limit=1440):
    f = font("display", size, 600)
    size = min(size, limit * size / max(1, f.measureText(words)))
    text(words, x, y, size, col, "display", 600, a=a)


def heading(kicker, words, t=2):
    a = smooth(t, -0.10, 0.42)
    with group(0, 12 * (1 - a)):
        north(105, 70, 19, GOLD)
        label(kicker, 143, 79, 24, GOLD, a)
        title(words, 86, 172, 76, a=a)


def backdrop(t, city=0):
    rect(0, 0, 1600, 800, lg(0, 380, 1600, 170, "092032", "102b3b", "0a1d2a"))
    if city:
        setpiece(skyline, offset=-22 + 10 * sin(t * 0.26), oy=35, scale=1.03, a=city * 0.61)
        rect(0, 0, 1600, 800, lg(0, 0, 0, 800, "061628dc", "0c263c37", "06162416", "081625d2"))
        rect(0, 0, 1600, 800, lg(0, 0, 1600, 0, "04162500", "04162500", "081b2aee", "081a29"))
        rain(t, 230, 0.85, 0.17)
    else:
        glow(237 + 85 * cos(t * 0.3), 560, 662, "2e7c87", 0.23)
        glow(1552, 15, 612, "9c6844", 0.13)
        rect(0, 0, 1600, 800, lg(0, 0, 0, 800, "06182920", "06182900", "06182980"))
        # The rain and the small lights link the diagrams to the bus stop.
        rain(t, 97, 0.66, 0.09)
    for j in range(18):
        x = (543 * j + 63 + 10 * sin(0.15 * t + j)) % 1610
        y = 600 + (131 * j % 240)
        glow(x, y, 16 + (j * 19 % 45), GREEN if j % 3 else GOLD, 0.06 + 0.024 * sin(0.64 * t + j))


def bed(x, y, shade):
    with group(x, y):
        oval(-2, 4, 76, 8, "311820", 0.31, 5)
        for i in [-63, 57]:
            rect(i, -9, 10, 17, "633640", r=3)
        rect(-68, -54, 13, 49, "673643", r=5)
        line(-65, -49, -65, -16, "e59c64", 2.4)
        rect(-59, -31, 118, 21, "ffe7ba", r=7)
        shape("M-56 -30 Q-60 -44 -47 -44L-29 -42 Q-21 -40 -19 -29Z", "fff3cf", "b77257", 1.8)
        shape(
            "M-13 -35H51Q66-35 65-20V-7H-21V-27Q-21-35-13-35Z", lg(0, -35, 0, -7, *shade), "593342", 2
        )
        stroke("M-10 -31H50Q60 -31 61 -24", "ffefbd", 2.1, 0.71)
        line(-11, -30, -11, -11, "ffe3af", 2.1, 0.5)
        rect(-68, -14, 140, 13, "643442", r=4)
        rect(56, -39, 14, 40, "804341", r=4)
        line(59, -34, 59, -8, "eaaa6a", 2.1)


def house(x, y, count, light, index=0):
    """A cutaway with a single warm room. Beds always share an unbroken floor."""
    with group(x, y):
        half = 116 if count == 1 else 296
        depth = (18, 29, 8)[index]
        wall = ("76454b", "2d5864", "925737")[index]
        trim = ("b66d58", "4b7e80", "be8752")[index]
        roof = ("8a4640", "35666b", "7d4846")[index]
        oval(0, 13, half + 18, 23, "041221", 0.63, 10)
        rect(-half, -233, 2 * half, 235, lg(-half, -205, half, 0, wall, "282f3e"), r=3)
        rect(-half, -213, 2 * half, 18, "081525", 0.44)
        for k in range(-187, -14, 18):
            line(-half, k, half, k, "fff3c2", 1.1, 0.13)
        rect(half - 55, -285 - depth, 29, 82, wall)
        rect(half - 60, -296 - depth, 39, 15, trim, r=2)
        line(half - 58, -296 - depth, half - 23, -296 - depth, "bad9d6", 2, 0.54)
        # Pitched eaves, flashing and attic light.
        roof_h = 293 + depth
        shape(poly([(-half, -206), (0, -roof_h), (half, -206)]), wall, "091925", 3.8)
        line(-half - 9, -207, 0, -roof_h, "061928", 21)
        line(0, -roof_h, half + 9, -207, "061928", 21)
        for side in (-1, 1):
            line(0, -roof_h - 4, side * (half + 9), -211, roof, 15)
            line(0, -roof_h - 7, side * (half + 12), -214, "bdd2be", 3, 0.66)
            line(-half * side, -199, -half * side, -3, trim, 9)
            line(-half * side, -199, -half * side, -3, "d6c496", 1.8, 0.51)
        if count == 1:
            oval(0, -246, 20, 20, "172a3b")
            oval(0, -246, 13, 13, "7eb6bb", 0.59)
            oval(0, -246, 13, 13, GOLD, 0.87 * light)
            ring(0, -246, 16, 16, "dfac71", 2.4)
            line(0, -259, 0, -233, "283f4d", 3)
            line(-13, -246, 13, -246, "283f4d", 3)
        else:
            rect(-178, -257, 356, 52, "102938", r=5)
            outline(-178, -257, 356, 52, "e2ba82", 2, 0.8, r=5)
            label(ROOM["site"], 0, -221, 25, GOLD, 1, "center", 3)
        rect(-half + 18, -183, 2 * half - 36, 157, "101b2d", r=3)
        outline(-half + 15, -186, 2 * half - 30, 163, trim, 6, 0.72, r=3)
        rect(-half + 25, -176, 2 * half - 50, 136, "203745")
        if light:
            with layer(light):
                glow(0, -119, half * 1.37, "ffad51", 0.34, 177)
                rect(
                    -half + 25,
                    -177,
                    2 * half - 50,
                    144,
                    lg(0, -187, 0, -32, "ca7049", "ffcf83", "ffe4ae", "d27e52"),
                )
                rect(-half + 25, -53, 2 * half - 50, 20, "985342")
                for k in range(count):
                    pos = (k - (count - 1) * 0.5) * 171
                    line(pos, -178, pos, -159, "694341", 2.7)
                    fill(
                        poly([(pos - 14, -145), (pos + 14, -145), (pos + 7, -160), (pos - 7, -160)]),
                        "884948",
                    )
                    star(pos, -145, 24, "ffffd5", 0.89)
                    bed(
                        pos,
                        -50,
                        [("ce785d", "7e3846"), ("468f96", "2e4b66"), ("be7b98", "754368")][
                            (index + k) % 3
                        ],
                    )
                glow(0, -135, half * 0.78, "ffb457", 0.11, 83)
        for side in (-1, 1):
            with group(side * (half - 22), -178, -side, sy=1):
                fill("M0 0H41Q39 35 11 74L19 141H0Z", "613641", 0.94)
                stroke("M8 2Q14 33 6 71L8 119", "d47e58", 3, 0.78)
                line(2, 77, 13, 77, "f2c67a", 4)
        rect(-half + 10, -36, 2 * half - 20, 14, trim, r=3)
        line(-half + 13, -35, half - 13, -35, "ffd395", 3, 0.51 + 0.32 * light)
        rect(-half - 9, -4, 2 * half + 18, 12, "163144", r=3)
        rect(-half - 8, -6, 2 * half + 16, 5, "66878a", r=1)
        glow(0, 13, half * 1.12, "ffbc6a", 0.19 * light, 16)
        for j in range(4):
            w = half * (0.91 - 0.19 * j)
            line(-w, 15 + j * 7, w, 15 + j * 7, "f8ad63", 2, 0.44 * light / (1 + j))


def yesterday(u):
    backdrop(u, 0.95)
    heading("Yesterday    /    Counting beds", "Can all three stay together?", u)
    for i, x in enumerate((210, 493, 780)):
        a = smooth(u, 0.21 + i * 0.58, 0.52 + i * 0.58)
        house(x, 597, 1, a, i)
    ripples(u, 47, 602, 787)
    rain(u, 135, 1.12, 0.13)
    rect(930, 205, 670, 485, lg(930, 0, 1600, 0, "0a1b2a00", "091d2ae8", "091d2a"))
    label("Total free beds", 993, 285, 25)
    for i, s in enumerate(("1", "+", "1", "+", "1", "=", "3")):
        a = smooth(u, 0.26 + 0.29 * i, 0.6 + 0.29 * i)
        text(
            s,
            1011 + 74 * i,
            375 + 13 * (1 - a),
            70,
            GOLD if i == 6 else PAPER,
            "mono",
            620,
            "center",
            a=a,
        )
    a = smooth(u, 2.58, 3.12)
    line(994, 421, 1490, 421, EDGE, 2, a * 0.86)
    label("Most in one room", 993, 497, 25, PALE, a)
    text("max(1, 1, 1)", 988, 576, 50, PAPER, "mono", 500, a=smooth(u, 3.26, 4.15))
    text("= 1", 1480, 576, 54, GOLD, "mono", 600, "right", a=smooth(u, 5.07, 5.48))
    a = smooth(u, 6.16, 6.78)
    if a:
        line(995, 618, 1027, 618, GOLD, 3, a)
        text("They need 3 in one room.", 1043, 630, 34, GOLD, "sans", 600, a=a)


def tonight(u):
    backdrop(u + 8, 0.86)
    heading("Tonight    /    RAG    /    Search, then write", "Should they board the bus?", u)
    house(411, 597, 3, smooth(u, -0.14, 0.5), 1)
    ripples(u, 35, 602, 795)
    rain(u, 156, 0.89, 0.12)
    a = smooth(u, 0.5, 1.07)
    text("Room 6   ·   Sleeps three", 409, 662, 35, PAPER, "sans", 550, "center", a=a)
    label(
        ROOM["now"] + "   /   AI replay   ·   No message sent",
        827,
        260,
        23,
        GOLD,
        smooth(u, 1.54, 2.12),
        spacing=2.05,
    )
    for i, ref in enumerate(PAGES):
        a = smooth(u, 2.4 + i * 0.61, 2.87 + i * 0.61)
        if not a:
            continue
        y = 348 + i * 103
        with group(29 * (1 - a), 0), layer(a):
            col = (GOLD, GREEN, PALE)[i]
            text(ref["status"].split()[-1], 830, y, 32, col, "mono", 550)
            text(ref["name"], 974, y, 34, PAPER, "sans", 600)
            text(("Available", "On hold", "For tomorrow")[i], 1504, y, 32, col, "sans", 550, "right")
            line(829, y + 32, 1505, y + 32, EDGE, 1.7, 0.72)
    a = smooth(u, 6.12, 6.73)
    title("Which record ranks first?", 828, 658, 48, GOLD, a=a, limit=675)


def arrow(start, end, reveal, color, weight):
    """Draw the stem and the travelling head in the same coordinate frame."""
    if reveal <= 0.001:
        return
    x, y = start
    dx, dy = end[0] - x, end[1] - y
    dist = hypot(dx, dy) * reveal
    head = min(31, dist * 0.44)
    with group(x, y, angle=degrees(atan2(dy, dx))):
        line(0, 0, dist - head * 0.8, 0, DARK, weight + 5, 0.88)
        line(0, 0, dist - head * 0.72, 0, color, weight)
        glow(dist, 0, 47, color, 0.38 - 0.20 * reveal)
        shape(
            poly(
                [
                    (dist, 0),
                    (dist - head, head * 0.53),
                    (dist - head * 0.82, 0),
                    (dist - head, -head * 0.53),
                ]
            ),
            color,
            DARK,
            1.6,
        )


def graph(u):
    x, y, k = 167, 639, 49

    def point(v):
        return x + v[0] * k, y - v[1] * k

    q = smooth(u, 0.46, 1.83)
    old = smooth(u, 2.45, 4.42)
    hold = smooth(u, 5.45, 6.67)
    for v in range(9):
        xx = x + v * k
        yy = y - v * k
        line(xx, y - 8.35 * k, xx, y, EDGE, 1.68, 0.43)
        line(x, yy, x + 9.45 * k, yy, EDGE, 1.68, 0.43)
        if v % 2 == 0:
            text(v, xx, y + 38, 26, PALE, "mono", 500, "center", a=0.93)
            if v:
                text(v, x - 21, yy + 8, 26, PALE, "mono", 500, "right", a=0.93)
    line(x, y, x, y - 8.55 * k, PALE, 2.6, 0.77)
    line(x, y, x + 9.6 * k, y, PALE, 2.6, 0.77)
    oldpt, holdpt = point(OLD["vector"]), point(HOLD["vector"])
    qpt = point(QUERY)
    if hold:
        a = atan2(*reversed(HOLD["vector"]))
        b = atan2(*reversed(QUERY))
        span = (b - a) * smooth(u, 6.13, 7.09)
        r = 174 + 7 * bell(u, 8.8, 0.65)
        arc = [(x + r * cos(a + span * i / 30), y - r * sin(a + span * i / 30)) for i in range(31)]
        fill(poly([(x, y), *arc]), GREEN, 0.20 * hold)
        stroke(poly(arc, False), GREEN, 4.2, hold)
    # The two collinear arrows share one origin. A wider gold shaft remains
    # visible on either side of the shorter ivory query, right down to zero.
    arrow((x, y), oldpt, old, GOLD, 18)
    arrow((x, y), holdpt, hold, GREEN, 8)
    arrow((x, y), qpt, q, PAPER, 8)
    ring(x, y, 8, 8, PAPER, 3)
    oval(x, y, 6, 6, DARK)
    for (xx, yy), title_, color, dx, dy, al, fade in (
        (qpt, "Q", PAPER, -27, -5, "right", q),
        (oldpt, OLD["id"], GOLD, 23, 11, "left", old),
        (holdpt, HOLD["id"], GREEN, 23, 14, "left", hold),
    ):
        text(title_, xx + dx, yy + dy, 31, color, "mono", 600, al, a=smooth(fade, 0.56, 1))


def vectors(u):
    backdrop(u)
    s = u - (CUES[4] - CUES[3])
    a = smooth(s, -0.23, 0.2)
    if a < 1:
        with layer(1 - smooth(a, 0, 0.5)):
            heading("Vector search    /    Two-number example", "Why does the old list rank first?", u)
    if a > 0:
        with layer(smooth(a, 0.5, 1)):
            heading("Linear algebra    /    Cosine similarity", "How closely do the arrows line up?")
    graph(u)
    if a < 1:
        with layer(1 - smooth(a, 0, 0.5)):
            for i, (name, detail, values, color, start) in enumerate(
                (
                    ("Q    The question", "Should they board?", QUERY, PAPER, 0.16),
                    (OLD["id"] + "    Old room list", "Same direction", OLD["vector"], GOLD, 2.29),
                    (HOLD["id"] + "    Signed hold", "A small angle", HOLD["vector"], GREEN, 5.33),
                )
            ):
                b = smooth(u, start, start + 0.47)
                if not b:
                    continue
                y = 298 + 143 * i
                with layer(b), group(0, 18 * (1 - b)):
                    text(name, 783, y, 38, color, "sans", 650)
                    text(f"({values[0]}, {values[1]})", 1486, y, 39, color, "mono", 550, "right")
                    d = smooth(u, start + 1.11, start + 1.68)
                    text(detail, 783, y + 48, 31, PALE, "sans", 500, a=d)
                    if i < 2:
                        line(785, y + 82, 1486, y + 82, EDGE, 1.7, 0.68)
    if a:
        with layer(smooth(a, 0.5, 1)):
            label("Record", 741, 281, 23)
            label("Angle to Q", 1225, 281, 23, align="right")
            label("Score", 1494, 281, 23, align="right")
            for i, (ref, color) in enumerate(((OLD, GOLD), (HOLD, GREEN))):
                y = 364 + 130 * i
                text(ref["name"], 742, y, 38, color, "sans", 650)
                text((f"{ref['angle']:.1f}°" if i else "0°"), 1224, y, 41, color, "mono", 500, "right")
                r = smooth(s, 0.53 + i * 0.83, 1.10 + i * 0.83)
                text(f"{ref['score']:.2f}", 1494, y + 4, 56, color, "mono", 650, "right", a=r)
                line(742, y + 68, 1495, y + 68, EDGE, 1.7, 0.75)
                c = smooth(s, 3.76 + i * 0.46, 4.31 + i * 0.46)
                text(ref["status"], 744, y + 42, 29, PALE, "sans", 500, a=c)
            b = smooth(s, 4.16, 4.91)
            title("The top result is out of date.", 741, 640, 52, GOLD, a=b, limit=753)


def calculation(u):
    """Work out the score in the learner's two-coordinate example, a column at a time."""
    backdrop(16.25 + u)
    heading("Worked example    /    The signed hold", "Where does 0.96 come from?", u)
    q = QUERY
    h = HOLD["vector"]
    prod = sum(x * y for x, y in zip(q, h, strict=True))
    lq, lh = hypot(*q), hypot(*h)
    label("Multiply each pair", 95, 255, 24)
    text("Question", 94, 345, 38, PAPER, "sans", 600)
    text(HOLD["id"], 94, 494, 39, GREEN, "mono", 550)
    for i, (x, y) in enumerate(zip(q, h, strict=True)):
        mid = 402 + 192 * i
        a = smooth(u, 1.08 + 0.68 * i, 1.47 + 0.68 * i)
        b = smooth(u, 1.77 + 0.70 * i, 2.24 + 0.70 * i)
        rect(mid - 74, 278, 148, 250, GOLD, 0.086 * a, r=20)
        outline(mid - 74, 278, 148, 250, GOLD, 2, a * 0.82, r=20)
        text(str(x), mid, 353, 70, PAPER, "mono", 650, "center")
        text("×", mid, 422, 47, GOLD, "mono", 650, "center", a=a)
        text(str(y), mid, 502, 70, GREEN, "mono", 650, "center")
        text(str(x * y), mid, 618 + 10 * (1 - b), 65, GOLD, "mono", 650, "center", a=b)
    text("+", 498, 614, 52, PALE, "mono", 550, "center", a=smooth(u, 2.75, 3.16))
    line(756, 248, 756, 655, EDGE, 2, 0.78)
    dot = smooth(u, 3.36, 3.91)
    label("Dot product", 842, 255, 24, PALE, dot)
    text(f"{q[0] * h[0]} + {q[1] * h[1]} = {prod}", 842, 329, 55, GOLD, "mono", 600, a=dot)
    sizes = smooth(u, 4.72, 5.3)
    label("Length of each arrow", 842, 416, 24, PALE, sizes)
    text(f"√({q[0]}² + {q[1]}²) = {lq:g}", 842, 484, 52, PAPER, "mono", 550, a=sizes)
    r = smooth(u, 5.97, 6.56)
    if r:
        with layer(r):
            text(f"{prod}", 950, 565, 49, GOLD, "mono", 650, "center")
            line(843, 585, 1057, 585, PALE, 3)
            text(f"{lq:g} × {lh:g}", 950, 647, 49, PAPER, "mono", 600, "center")
    b = smooth(u, 7.04, 7.7)
    text("=", 1117, 611, 59, PALE, "mono", 500, "center", a=b)
    if b:
        glow(1335, 586, 216, GREEN, 0.15 * b, 80)
        text(f"{prod / (lq * lh):.2f}", 1324, 617, 87, GREEN, "mono", 650, "center", a=b)


# Titles come straight from the same local curricula the learner can open.
def reference_titles():
    root = ROOT.parents[1] / "courses"
    refs = {}
    for course, short in [("mathematics", "Math"), ("computer-science", "CS")]:
        lessons = json.loads((root / (course + ".json")).read_text())["lessons"]
        for code, lesson in lessons.items():
            refs[code] = f"{short}   {code}    ·    {lesson['title']}"
    return refs


TITLES = reference_titles()
LESSON_CODES = (None, "CT05", "CT06", "X04", "X04", "X04", "A03", "FN05", "D01", "T04", "T04", "P06")


def reference(t):
    i = max(k for k, start in enumerate(CUES) if start <= t)
    key = LESSON_CODES[i]
    if not key:
        return
    end = CUES[i + 1] if i < len(CUES) - 1 else DURATION
    alpha = smooth(t - CUES[i], 0.15, 0.62) if key != LESSON_CODES[i - 1] else 1
    if i + 1 < len(CUES) and LESSON_CODES[i + 1] != key:
        alpha *= 1 - smooth(t, end - 0.32, end)
    text(TITLES[key], 1508, 79, 26, PALE, "sans", 540, "right", a=0.93 * alpha)


def threshold(u):
    backdrop(u + 17)
    heading("Search experiment    /    Two closest matches", "What if we raise the cutoff?", u)
    left, right = 531, 1294

    def xloc(score):
        return mix(left, right, (score - 0.9) * 10)

    cutoff = round(0.95 + 0.04 * smooth(u, 1.26, 3.36), 3)
    marker = xloc(cutoff)
    rect(left, 302, marker - left, 214, "702f34", 0.23, r=6)
    rect(marker, 302, right - marker, 214, "2ea985", 0.14, r=6)
    for i in range(6):
        x = xloc(0.9 + i * 0.02)
        line(x, 304, x, 522, EDGE, 2, 0.62)
        text(f"{0.9 + i * 0.02:.2f}", x, 561, 26, PALE, "mono", 500, "center")
    line(marker, 282, marker, 529, PAPER, 3.6, 0.94)
    fill(poly([(marker - 12, 278), (marker + 12, 278), (marker, 294)]), PAPER)
    rect(marker - 125, 212, 250, 65, PAPER, r=13)
    text("Cutoff", marker - 97, 254, 30, DARK, "sans", 650)
    text(
        f"{cutoff:.3f}" if 0.95 < cutoff < 0.99 else f"{cutoff:.2f}",
        marker + 98,
        255,
        32,
        DARK,
        "mono",
        620,
        "right",
    )
    for i, (ref, name, color) in enumerate(((OLD, "Available", GOLD), (HOLD, "On hold", GREEN))):
        y = 355 + 111 * i
        x = xloc(ref["score"])
        shown = int(ref["score"] >= cutoff)
        line(left, y, right, y, "75939e", 2, 0.61)
        label(ref["status"], 94, y - 18, 22, PALE, spacing=1.65)
        text(name, 93, y + 32, 42, color, "sans", 640, a=0.65 + 0.35 * shown)
        rim = 16 + 3 * bell(u, 2.1, 0.2)
        glow(x, y, 62, color, 0.46 * shown)
        oval(x, y, rim + 3, rim + 3, DARK)
        oval(x, y, rim, rim, color, shown)
        ring(x, y, rim, rim, color if shown > 0.5 else BRICK, 3, 0.9)
        if shown < 1:
            line(x - 7, y - 7, x + 7, y + 7, BRICK, 3, 1 - shown)
            line(x - 7, y + 7, x + 7, y - 7, BRICK, 3, 1 - shown)
        if shown > 0:
            label("Kept", 1493, y + 11, 25, GREEN, shown, "right")
        if shown < 1:
            label("Hidden", 1493, y + 11, 25, BRICK, 1 - shown, "right")
    a = smooth(u, 3.7, 4.58)
    if a:
        title("The AI loses the warning and keeps the old list.", 95, 653, 52, GOLD, a=a, limit=1370)


def record_panel(u):
    b = smooth(u, -0.28, 0.39)
    with group(87, 238 + 15 * (1 - b)), layer(b):
        rect(4, 11, 645, 401, "020f1e", 0.73, 24, 10)
        rect(0, 0, 645, 401, lg(0, 0, 522, 437, "224655", "193848", "0f2a39"), r=22)
        outline(0, 0, 645, 401, "6b9ca0", 2, 0.7, r=22)
        north(48, 54, 19, GREEN)
        label(HOLD["id"] + "   /   Night desk", 83, 62, 24, GREEN)
        text(ROOM["held"], 601, 64, 31, PALE, "mono", 500, "right")
        line(37, 103, 608, 103, EDGE, 2)
        text(ROOM["site"], 42, 155, 31, PALE, "sans", 540)
        title("Room " + str(ROOM["number"]), 40, 235, 63)
        rect(388, 175, 212, 74, "76542b", 0.72, 13)
        label("On hold", 494, 222, 25, GOLD, 1, "center")
        line(37, 276, 608, 276, EDGE, 2)
        flash = smooth(u, 5.11, 6.2)
        if flash:
            outline(26, 299, 593, 79, GOLD, 2, flash, r=8)
            rect(26, 299, 593, 79, GOLD, 0.084 * flash, 8)
        text("Held for", 45, 350, 34, PAPER, "sans", 530)
        line(289, 339, 330, 339, PALE, 4)
        if flash:
            glow(308, 339, 111, GOLD, flash * (0.21 + 0.12 * sin(2 * u)), 61)
            line(289, 339, 330, 339, GOLD, 5, flash)
            label("Blank", 587, 349, 24, GOLD, flash, "right")


def human_reply(u):
    # Cut back to the family after reading the night clerk's record.
    from ink import clip
    from rain import waiting_room

    t = 76.2 + u
    with clip((0, 0, 832, 800)):
        with group(-253, 0):
            waiting_room(t, 0.19)
        with group(165 + 4 * u, 2 - u * 4, 0.99 + 0.008 * u):
            cut.mother(t)
        rect(0, 0, 833, 800, lg(358, 0, 830, 0, "0d263500", "0d263521", "0d2635ff"))
    rect(826, 0, 774, 800, lg(826, 0, 1600, 0, "0d2635", "122c3a", "0e2233"))
    north(870, 146, 18, GOLD)
    label("What Maya can say", 911, 155, 25, GOLD)
    for i, phrase in enumerate(
        (
            "“I can see a hold.",
            "I’ll ask the night desk",
            "if it covers all three",
            "of you when you arrive.”",
        )
    ):
        a = smooth(u, -0.2 + i * 0.15, 0.23 + i * 0.15)
        title(phrase, 842, 273 + 78 * i + 9 * (1 - a), 59, PAPER, a, limit=678)
    a = smooth(u, 1.85, 2.32)
    line(846, 570, 1511, 570, EDGE, 2, a)
    text("Check case, room, group size and time.", 846, 634, 33, GREEN, "sans", 550, a=a)


def evidence(u):
    v = u - (CUES[8] - CUES[7])
    answer = smooth(v, 4.19, 4.91)
    if answer < 1:
        backdrop(25 + u)
        heading("Second replay    /    Old room list removed", "What does the record actually say?", u)
        record_panel(u)
        a = smooth(u, 1.66, 2.38)
        if a:
            with group(848, 0), layer(a):
                label("AI draft    /    Never sent", 0, 284, 24, BRICK)
                for i, phrase in enumerate(
                    ("“Room 6 is reserved", "for your family.", "Go ahead and board", "[N-18].”")
                ):
                    col = GREEN if i == 3 else PAPER
                    reveal = smooth(u, 1.71 + i * 0.22, 2.25 + i * 0.22)
                    title(phrase, 0, 373 + 75 * i + 8 * (1 - reveal), 58, col, reveal, limit=671)
                w = smooth(u, 4.75, 5.62)
                if w:
                    face = font("display", 58, 600)
                    start = face.measureText("for ")
                    line(start, 467, start + w * face.measureText("your family"), 467, BRICK, 4.6)
                    glow(213, 459, 184, BRICK, 0.08 * w, 47)
                tip = smooth(u, 5.44, 6.46)
                if tip:
                    stroke("M-24 585 Q-76 587 -119 576", GREEN, 2.6, tip)
                    fill("M-131 572L-108 567L-113 588Z", GREEN, tip)
    if answer:
        if answer < 1:
            with layer(answer):
                human_reply(v - 4.19)
        else:
            human_reply(v - 4.19)


def mark(x, y, k, scale=1):
    col = (GREEN, BRICK, GOLD)[k]
    if not scale:
        return
    with group(x, y, scale):
        if k == 0:
            oval(0, 0, 9, 9, col)
        elif k == 1:
            line(-6, -6, 6, 6, col, 5.5)
            line(6, -6, -6, 6, col, 5.5)
        else:
            fill("M0-11L11 0L0 11L-11 0Z", col)


def workload(u):
    backdrop(40 + u)
    w = u - (CUES[10] - CUES[9])
    v = u - (CUES[11] - CUES[9])
    explain = smooth(w, -0.2, 0.32)
    step = smooth(v, -0.1, 0.56)
    if explain < 1:
        with layer(1 - smooth(explain, 0, 0.5)):
            heading(
                "Statistics    /    100 requests, two replays",
                "How often does the assistant get it wrong?",
                u,
            )
    if explain > 0 and step < 1:
        with layer(smooth(explain, 0.5, 1) * (1 - smooth(step, 0, 0.5))):
            heading("Error rate    /    Direct answers only", "How often was a direct answer wrong?")
    if step:
        with layer(smooth(step, 0.5, 1)):
            heading("Staff capacity    /    15 reviews", "Which requests would you send for review?")
    line(793, 250, 793, 657, EDGE, 1.7, 0.72)
    for i, desk in enumerate(PILOT["desks"]):
        x = 102 + i * 756
        counts = tuple(desk[k] for k in ("correct", "wrong", "referred"))
        title(desk["name"], x, 282, 52)
        base = (1.67, 4.44)[i]
        for n in range(PILOT["requests"]):
            px, py = x + 12 + (n % 10) * 28, 331 + (n // 10) * 28
            k = 0 if n < counts[0] else 1 if n < sum(counts[:2]) else 2
            m = smooth(u, 0.19 + n * 0.009, 0.47 + n * 0.009)
            ring(px, py, 8, 8, EDGE, 2.2, m * 0.91)
            amount = smooth(u, base + n * 0.012, base + 0.28 + n * 0.012)
            if k == 2 and explain and step < 1:
                level = 1 - explain * (1 - step)
            elif step and k == 2:
                level = 1 + step * 0.08
                glow(px, py, 20, GOLD, step * (0.16 + 0.04 * sin(2 * v)))
            elif step:
                level = 1 - step * 0.13
            else:
                level = 1
            if amount:
                mark(px, py, k, amount * level)
        for j, desc in enumerate(["correct", "wrong", "reviews"]):
            a = smooth(u, base + 0.19 + j * 0.46, base + 0.54 + j * 0.46)
            y = 376 + 91 * j
            if not a:
                continue
            col = (GREEN, BRICK, GOLD)[j]
            if j == 2:
                a *= 1 - 0.78 * explain * (1 - step)
            with layer(a):
                mark(x + 354, y - 13, j, 1.04)
                text(str(counts[j]), x + 446, y, 47, col, "mono", 600, "right")
                text(desc, x + 466, y, 34, PAPER, "sans", 520)
        if explain and step < 1:
            replies = counts[0] + counts[1]
            a = smooth(w, 0.90 + 3.11 * i, 1.51 + 3.11 * i) * (1 - smooth(step, 0, 0.5))
            text(f"{counts[1]} wrong / {replies} replies", x, 663, 34, PAPER, "sans", 590, a=a)
            b = smooth(w, 3.12 + i * 2.85, 3.66 + i * 2.85) * (1 - smooth(step, 0, 0.5))
            text(f"{counts[1] / replies:.1%}", x + 568, 665, 43, BRICK, "mono", 630, "right", a=b)
        if step:
            cap = PILOT["capacity"]
            above = counts[2] - cap
            desc = (
                f"{counts[2]} of {cap} reviews used"
                if above <= 0
                else f"{counts[2]} reviews, {above} over the limit"
            )
            text(desc, x, 667, 34, GOLD if above > 0 else GREEN, "sans", 630, a=smooth(step, 0.5, 1))


def frame(t):
    if t < CUES[1]:
        cut.guide_intro(t)
        if t < 0.27:
            rect(0, 0, 1600, 800, DARK, 1 - smooth(t, -0.02, 0.27))
        return
    if t < CUES[2]:
        yesterday(t - CUES[1])
    elif t < CUES[3]:
        tonight(t - CUES[2])
    elif t < CUES[5]:
        vectors(t - CUES[3])
    elif t < CUES[6]:
        calculation(t - CUES[5])
    elif t < CUES[7]:
        threshold(t - CUES[6])
    elif t < CUES[9]:
        evidence(t - CUES[7])
    else:
        workload(t - CUES[9])
    reference(t)
    finish(t, 0.065)
    if t > DURATION - 0.69:
        rect(0, 0, 1600, 800, "050f1b", smooth(t, DURATION - 0.69, DURATION - 0.04))


if __name__ == "__main__":
    render(frame)
