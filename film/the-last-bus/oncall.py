"""The one shot at the other end of Maya's call, seen through the learner's eyes."""

from math import cos, sin
from random import Random

from dialogue import voice
from ink import (
    bell,
    camera,
    clip,
    fill,
    glow,
    group,
    layer,
    lg,
    line,
    north,
    outline,
    oval,
    pulse,
    radial,
    ramp,
    rect,
    ring,
    shape,
    smooth,
    star,
    stroke,
    text,
)
from people import adult

PAPER = "faf1d2"
TEAL = "87edd0"
INK = "091428"
GOLD = "ffd08d"


def badge():
    # A small practical light catches the edges of the plastic sleeve.
    rect(-302, -206, 608, 431, "030916", 0.78, 32, 12)
    rect(-302, -213, 606, 427, lg(-300, -213, 300, 211, "9fbbad", "7a7566", "182f3b", "c8ac82"), r=33)
    rect(-295, -207, 591, 412, "0a1b2c", r=27)
    rect(-279, -190, 561, 378, lg(-260, -165, 147, 185, "f9db9e", "fbdfb4", "eec388"), r=14)
    rect(-279, -190, 561, 125, lg(-281, -184, 270, -76, "114254", "25605b", "1c4050"), r=12)
    rect(-279, -85, 561, 31, "153e4d")
    north(-224, -115, 31, GOLD)
    text("NORTHSTAR", -170, -101, 37, "ffe2a2", "sans", 700, tracking=5.4)
    text("Evan", -230, 52, 79, "153342", "sans", 720, tracking=-2.3)
    text("Engineer", -12, 49, 46, "314848", "sans", 550, tracking=-0.7)
    rect(-226, 86, 213, 63, "1b4149", r=6)
    text("ON CALL", -120, 129, 33, PAPER, "sans", 700, "center", 2.7)
    rng = Random(45)
    x = 40
    while x < 231:
        w = rng.uniform(1, 6)
        rect(x, 88, w, 56, "28414c", 0.84)
        x += w + rng.uniform(2, 7)
    fill("M31-189L164-189L-67 188H-198Z", "ffffe8", 0.09)
    fill("M184-190L209-190L-33 188H-56Z", "ffffe8", 0.10)
    stroke("M-298 127V-177Q-296-207-268-208H222", "f4ffdc", 3, 0.61)
    outline(-282, -194, 566, 386, "fbf4d2", 2, 0.51, r=16)
    # Anchor and swivel. The strap never crosses the job title.
    rect(-81, -192, 162, 30, INK, r=14)
    rect(
        -53,
        -261,
        106,
        94,
        lg(-53, -261, 60, -190, "223540", "9ea7a0", "374854", "f4cd82", "314654"),
        r=14,
    )
    rect(-43, -262, 86, 76, lg(-32, -241, 31, -207, "547180", "233338", "475867"), r=7)
    line(-43, -180, 43, -180, "fee3a1", 4, 0.72)
    ring(1, -242, 22, 21, "101c28", 8)
    ring(-2, -245, 22, 22, "c2b378", 5)
    glow(-276, -163, 231, "ffb362", 0.31)
    star(42, -184, 31, "ffe397", 0.86)


def tabletop():
    rng = Random(34)
    rect(
        -235, -185, 2110, 1210, lg(0, 225, 1540, 387, "182333", "695149", "634533", "2f323d", "122133")
    )
    for i in range(180):
        y = rng.uniform(-150, 875)
        x = rng.uniform(-360, 1472)
        w = rng.uniform(215, 1220)
        line(
            x,
            y,
            x + w,
            y + w * 0.08,
            "faaf65" if i % 3 else "080f21",
            rng.uniform(0.5, 4),
            rng.uniform(0.025, 0.099),
        )
    for y in (-70, 240, 660):
        line(-9, y, 1643, y + 134, "180f1c", 6, 0.72)
        line(-9, y + 6, 1643, y + 140, "dda264", 2, 0.42)
    # Out of focus laptop, chipped edge, narrow amber status light.
    with group(-293, -247, 0.97, 9):
        rect(-12, 22, 883, 635, "05091a", 0.78, 43, 18)
        rect(-6, -12, 878, 612, lg(0, 0, 875, 600, "1e2d3a", "3d5868", "101b2c"), r=39)
        rect(-6, -25, 877, 618, lg(0, 0, 880, 612, "4a6777", "284353", "47606a"), r=40)
        outline(5, -17, 863, 606, "95aca7", 3, 0.56, r=32)
        rect(0, 1, 837, 410, "132036", r=14)
        for j in range(5):
            for k in range(11):
                xx, yy = k * 78 - 23, 9 + j * 80
                rect(xx, yy, 69, 67, "080f21", r=12)
                rect(xx + 2, yy, 66, 61, lg(xx, yy, xx + 60, yy + 65, "375467", "12253a"), r=10)
                if k >= 4:
                    text(
                        "0123456789QWERTYUIOPASDFGHJKLZXCVBNM<>?*[]+/-:{}|@^$&%~"[(j * 11 + k) % 54],
                        xx + 33,
                        yy + 37,
                        21,
                        "b5d8d8",
                        "sans",
                        550,
                        "center",
                        a=0.71,
                    )
        outline(154, 426, 452, 126, "182638", 4, 0.74, r=15)
        rect(645, 553, 114, 6, INK, r=3)
        oval(794, 549, 6, 6, GOLD)
        glow(794, 549, 64, "ffbe6f", 0.51)
    for x, y, z in [(1485, 91, 193), (1459, 112, 184)]:
        ring(x, y, z, z, "c38759", 7, 0.22)
    with group(1508, 17):
        oval(11, 38, 180, 180, "050c1e", 0.79, 21)
        ring(14, 197, 61, 94, "15293a", 36)
        ring(14, 183, 61, 94, "a66e53", 21, 0.93)
        oval(0, 0, 178, 178, lg(-179, -7, 153, 124, "f6c679", "a05f42", "1a2537"))
        oval(0, -7, 166, 166, radial(21, -30, 161, "271c26", "452c2f", "28202a"))
        ring(6, -5, 157, 157, "ab6445", 2, 0.57)
        stroke("M-147 11Q-125 106-27 136", "ef9562", 5, 0.52)
        for j in range(32):
            a = rng.uniform(0.6, 1.99)
            oval(150 * cos(a), 150 * sin(a), rng.uniform(1, 3.6), rng.uniform(1, 4), "c99055", 0.51)
    # Cable, cheap pencil and lanyard.
    stroke("M1535 861C1312 552 1284 284 1524-52", "05091b", 24, 0.69, 7)
    stroke("M1544 863C1321 543 1291 278 1533-62", "0e2030", 17)
    stroke("M1554 861C1324 541 1299 277 1540-66", "59606d", 2.3)
    with group(361, 788, 1, -4):
        rect(-458, -10, 781, 48, "0a1025", 0.78, 6, 8)
        rect(-461, -15, 755, 35, lg(0, -17, 1, 21, "e5a556", "b66235", "7a3539"), r=3)
        rect(-455, -6, 753, 9, "eba04b")
        fill("M296-15L367 4L296 20Z", "e4b67d")
        fill("M296 9L367 4L296 20Z", "a1674e")
        fill("M346-1L371 4L346 9Z", "152230")
    for route in ("M746-48Q457 43 458 207T423 272", "M-55 131Q87 87 236 151L423 264"):
        stroke(route, "070e1d", 67, 0.65, 11)
        stroke(route, "113041", 65)
        stroke(route, "2b6569", 55)
        stroke(route, "467777", 44)
        stroke(route, "23505a", 37)
    with group(430, 476, 0.954, -9.8):
        badge()
    glow(694, 224, 680, "ff993e", 0.20)


def handset_icon(x, y, angle, scale=1):
    with group(x, y, scale, angle):
        fill(
            "M-35-31Q-25-44-15-34L-6-16Q-3-10-11-4L-16 0Q-10 15 5 20L13 11Q18 7 23 10L38 18Q43 25 38 32Q30 45 12 40C-12 34-43 3-41-15Q-40-26-35-31Z",
            "fffbe8",
        )


def maya_photo():
    with clip("M0-123A123 123 0 1 1 0 123A123 123 0 1 1 0-123Z"):
        rect(-131, -133, 266, 268, lg(-73, -108, 75, 104, "da9264", "5e7a83", "1b4456"))
        with group(69, -109, -0.385, sy=0.385):
            adult(17.31, True, 0, 0.16, 1, (-0.32, -0.22), 0.33, 0.37, -3, -0.7)


def screen(t, r):
    pickup = smooth(t, 85.02, 85.23)
    # The case, side buttons, black frame and earpiece have separate highlights.
    rect(-262, 4, 528, 992, lg(-261, 34, 262, 587, "bf975f", "31424a", "081323", "395769"), r=82)
    rect(-265, 170, 8, 102, "5e6c71", r=4)
    rect(259, 253, 9, 132, "0a1423", r=4)
    rect(-259, 0, 518, 989, "091323", r=79)
    outline(-255, 5, 509, 981, "526677", 2, 0.91, 76)
    outline(-260, 0, 520, 990, "f5bd80", 1.9, 0.62, 77)
    rect(-238, 21, 476, 944, lg(0, 37, 51, 909, "244453", "1d5360", "153249", "141d34"), r=62)
    rect(-81, 35, 162, 31, "060e1e", r=17)
    rect(-52, 45, 87, 9, "172139", r=5)
    oval(59, 49, 8, 8, "132841")
    oval(57, 48, 3.2, 3.2, "619ebc")
    text("19:48", -188, 65, 23, "f4f7e0", "sans", 620)
    outline(144, 47, 38, 17, "e6f3e8", 2, 0.96, 4)
    rect(147, 50, 29, 11, "e5f8e9", r=2)
    rect(184, 51, 3, 8, "e5fbdb", r=2)
    for j in range(4):
        rect(104 + j * 8, 60 - j * 4, 5, 4 + j * 4, "dfefde", r=2)
    with group(0, 255):
        for i in (0, 0.5):
            q = ((t - 83.05) * 0.87 + i) % 1
            ring(0, 0, 133 + q * 75, 133 + q * 75, TEAL, 2.6, (1 - q) * 0.72 * (1 - pickup))
        glow(0, 0, 248, TEAL, 0.09 + 0.14 * r)
        ring(0, 0, 129, 129, GOLD, 2.5, 0.75 + 0.22 * r)
        maya_photo()
    text("Maya Chen", 0, 473, 64, "fff9eb", "sans", 650, "center", -1)
    text("Placement desk", 0, 523, 39, "bfdddb", "sans", 520, "center")
    if pickup < 1:
        with layer(1 - pickup):
            for x, color in ((-115, "ce5b56"), (115, "43c398")):
                halo = 0.25 + 0.09 * r if x > 0 else 0.07
                glow(x, 659, 137, color, halo)
                oval(x, 659, 67, 67, color)
                ring(x, 659, 67, 67, "cff1d2", 2, 0.36)
                handset_icon(x, 659, 136 if x < 0 else -5, 0.79)
    if pickup:
        with layer(pickup):
            text("Connected", 0, 623, 39, TEAL, "sans", 600, "center")
            for j in range(-9, 10):
                h = (
                    3
                    + abs(sin(t * 18 + j * 0.28))
                    * abs(cos(0.6 * j))
                    * max(voice("may", t)[0], voice("evan", t)[0])
                    * 40
                )
                line(j * 14, 678 - h, j * 14, 678 + h, TEAL, 5, 0.91)
    fill("M-236 261L61 22H115L-237 329Z", "cbecf2", 0.037)
    glow(-191, 92, 92, GOLD, 0.15)


def tap():
    # The learner's hand comes up from the lower right, not from Maya's desk.
    d = "M-68 732Q-62 588-57 431Q-81 302-63 192L-53 52Q-47-10-5-24Q46-34 58 42Q65 110 52 187Q70 229 66 347Q80 333 125 346Q168 347 182 385L226 536Q267 642 201 759Z"
    fill(d, "090d1e", 0.6, 8)
    shape(d, lg(-81, 108, 99, 150, "f3bc9f", "de927c", "a7646a", "613e52"), "2e1c2c", 4)
    with clip(d):
        fill("M-72-27H-26Q-54 91-20 178Q-52 284-11 416Q-25 575 92 630H-86Z", "ffd9a6", 0.35)
        fill("M6-55Q60 38 35 159Q52 222 36 334L57 464L222 606V-68Z", "6b3843", 0.25)
        stroke(
            "M-60 147Q-11 184 33 163M-28 175Q-8 191 21 177M-60 347Q-17 374 38 349M-17 368L18 364",
            "a05952",
            4,
        )
        stroke("M-47 148Q-7 167 14 158M-44 346Q-8 358 14 349", "ffbb91", 3, 0.75)
        stroke("M-49 18Q-3-58 50 16", "8fe9d5", 13, 0.87)
        stroke("M-53 26L-63 182Q-73 291-57 350", "82c9c7", 8, 0.75)
        stroke("M65 340L83 462", "88454d", 11, 0.73)
    shape(
        "M-39 43Q-37 1-12-2Q31-8 37 22L41 91Q40 132 4 132Q-41 135-42 94Z",
        lg(-49, 14, 38, 85, "ffdebf", "f0b4a1", "cd877a"),
        "a76159",
        2.2,
    )
    stroke("M-33 31Q-27 0 16 11", "ffedcd", 7, 0.96)
    stroke("M-32 49L-33 87", "fff1d6", 7, 0.45)
    stroke("M-32 118Q-4 144 33 120", "ffc89f", 4)
    glow(-13, -13, 101, TEAL, 0.33, 52)


def engineer(t):
    u = ramp(t, 83.32, 86.49)
    v = smooth(t, 84.26, 85.38)
    wobble = pulse(t, 83.04, 83.11, 83.63, 83.72) + pulse(t, 84.2, 84.31, 84.94, 85.02)
    tap_in = smooth(t, 84.35, 85.02)
    tap_out = smooth(t, 85.14, 85.80)
    touch = bell(t, 85.05, 0.075)
    with camera(741 + 187 * u + 89 * v, 397 + 16 * u, 1.016 + 0.074 * u + 0.105 * v, -1.53 + 2.41 * u):
        tabletop()
        with group(1060, 397):
            glow(0, 55, 480, "53c4b4", 0.21 + 0.13 * wobble, 568)
        angle = 7.1 - 0.43 * bell(t, 85.11, 0.17) + 0.13 * sin(119 * t) * wobble
        with group(1114 + 2.1 * sin(109 * t) * wobble, -4 + 1.43 * sin(69 * t) * wobble, 0.925, angle):
            rect(-252, 13, 553, 951, "030b1b", 0.83, 102, 18)
            screen(t, wobble)
            if t > 84.25:
                x = 106 + 331 * (1 - tap_in) + 237 * tap_out
                y = 641 + 321 * (1 - tap_in) + 399 * tap_out
                with group(
                    x,
                    y,
                    1.01 + 0.17 * (1 - tap_in) - 0.034 * touch,
                    -31 - 12 * (1 - tap_in) - 4 * tap_out,
                ):
                    with group(7, 7):
                        glow(-12, 11, 124, TEAL, touch * 0.46)
                    tap()
        glow(1528, 238, 400, "ff9656", 0.11)
    rect(0, 0, 1600, 800, lg(0, 0, 1600, 0, "0b183176", "06112700", "000d1800", "0713215c"))
