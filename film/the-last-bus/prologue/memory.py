"""Two keyboards, a map, a promise."""

from math import sin
from random import Random

from ink import (
    anim,
    bell,
    camera,
    clip,
    fill,
    glow,
    group,
    layer,
    lg,
    line,
    outline,
    oval,
    radial,
    ramp,
    rect,
    ring,
    setpiece,
    shape,
    smooth,
    stroke,
    text,
)
from ink import star as glint

from .cast import boy, dad
from .home import home_boy, home_dad, interior, score_paper
from .keepsakes import pass_card, star
from .light import dust, pool
from .piano import hand
from .script import lips


def plate():
    r = Random(176)
    rect(0, 0, 1600, 800, lg(36, 117, 520, 795, "25101e", "ac5b2c", "50212a", "160e1a", "793c2a"))
    for i in range(84):
        x = r.uniform(0, 1600)
        stroke(
            f"M{x} 0 q-30 124 0 280 t20 510",
            "621e1c" if i % 2 else "eca959",
            r.uniform(1, 4),
            r.uniform(0.09, 0.34),
        )
    rect(
        0,
        12,
        1600,
        440,
        lg(0, 12, 21, 432, "280f1b", "e5933f", "ffe692", "b46430", "de9c40", "62222a", "371320"),
        r=27,
    )
    rect(0, 35, 1600, 218, lg(536, 19, 1285, 235, "d77427", "f8c665", "b56e32", "613324"))
    for y in [52, 236, 390]:
        line(0, y - 11, 1600, y - 11, "6f3226", 17)
        line(0, y, 1600, y, "ffd975", 6)
    rect(0, 439, 1600, 53, lg(60, 441, 22, 501, "440e22", "a31b30", "702235"))
    for i in range(19):
        x = 6 + i * 89
        y = 109 + (i % 3) * 86
        oval(x + 15, y + 24, 48, 47, "471324", 0.65, 6)
        for rad, color in [(41, "b37949"), (34, "4b3440"), (25, "a36d40")]:
            oval(x, y, rad, rad, color)
        for v in [-1, 1]:
            line(x + 26 + v * 5, y, x - 20 + v * 6, 800, "290f23", 8, 0.61, 6)
            line(
                x + 17 + v * 5,
                y,
                x - 23 + v * 5,
                800,
                lg(x, y, x - 21, 800, "431829", "fff7ae", "b05c34", "ffcf64", "682825"),
                5,
            )
        with group(x, y, 1, r.uniform(-25, 30)):
            oval(3, 6, 28, 30, "2d2330")
            ring(1, 4, 25, 28, "928576", 4)
            rect(-21, -24, 44, 46, lg(-14, -21, 27, 27, "fff4ae", "ae8057", "51303a"), r=5)
            line(-18, -18, 16, -18, "fff4c0", 4)
        for j in range(6):
            line(x + 1, y + 35 + j * 4, x + 32, y + 39 + j * 4, "331827", 1.7)
        for a, b, c in [(1, "390e1b", 16), (0, "e8b864", 9), (-4, "e49348", 4)]:
            line(x + 8 + a, y + 101, x + 24 + a, y + 111, b, c)
    for x in [298, 1191]:
        shape(
            f"M{x} 0L{x + 15} 0L{x + 74} 800L{x - 101} 800Z",
            lg(x - 80, 201, x + 78, 200, "863f24", "f6b852", "ffdc82", "b2682a", "49222a"),
            "431324",
            7,
        )
    fill("M345 521L537 535L582 461L467 515Z", "300e19")
    shape(
        "M328 532L507 507L552 513L415 790L357 791Z",
        lg(420, 513, 399, 721, "c43e36", "96202b", "421329"),
        "391019",
        5,
    )
    oval(431, 539, 98, 19, "e46041")


def tuning(t):
    u = smooth(t, 12.63, 15.9)
    x, y = 806, 109
    with camera(742 + 118 * u, 334 + 79 * u, 1.37 - 0.24 * u, 6 - 10 * u):
        setpiece(plate)
        a = anim(
            t, (12.82, 23), (13.16, 29), (13.27, 28), (13.72, 26), (14.01, 34), (14.21, 33), (15.33, 36)
        )
        with group(x, y, 1, a):
            oval(16, 22, 85, 84, "331524", 0.54, 12)
            line(0, 31, 1010, 67, "140b17", 93, 0.65, 17)
            oval(0, 0, 64, 64, lg(-38, -42, 40, 41, "151329", "eecb88", "977257", "342033"))
            rect(
                -20,
                -25,
                472,
                55,
                lg(-21, -25, -21, 30, "846050", "fff5cc", "d49d62", "442538", "1f1626"),
                r=12,
            )
            rect(-12, -21, 442, 10, "ffe6a3", 0.67, 3)
            oval(0, 0, 49, 49, radial(-24, -33, 76, "fff4b0", "deac6e", "86634a", "472634"))
            ring(0, 0, 40, 40, "ecbf76", 2)
            oval(0, 0, 21, 21, "704037")
            line(-9, 12, 11, -14, "452339", 5)
            for xx, h in [(310, 32), (328, 35), (350, 50), (379, 66), (395, 57)]:
                rect(
                    xx,
                    -h,
                    32,
                    2 * h,
                    lg(xx, -h, xx, h, "4a2630", "e78936", "ffea8a", "813a27", "431524", "b0642c"),
                    r=5,
                )
            rect(
                400,
                -85,
                730,
                167,
                lg(420, -83, 420, 82, "491623", "f39f4d", "ad3e24", "632029", "240f1c", "4c1421"),
                r=45,
            )
            for j in range(14):
                stroke(f"M440 {-64 + j * 8}q182 {32 * sin(j)} 484 0", "fac272", 2, 0.19)
            line(446, -58, 997, -58, "ffda83", 5, 0.63)
            for xx in [436, 446, 494, 502, 896, 913]:
                rect(xx, -79, 6, 159, "431525", 0.83, 4)
            glint(363, -26, 13, "ffee97", 0.7 + 0.3 * sin(t * 5.5))
    with layer(blur=9), group(-224, 320 + 152 * u, 1.1, -12):
        rect(0, -26, 451, 551, lg(67, 90, 356, 91, "421627", "742932", "da7641", "4c1723"), r=17)
        for j in range(11):
            line(174 + 18 * j, 3, 153 + 18 * j, 580, "fda55e", 3, 0.54)
    rect(0, 0, 1600, 800, lg(491, 621, 487, 796, "220c1700", "110f21bb"))
    pool(764, 179, 780, 0.35)
    dust(t, 63, 124 * u)


def letter(x, y, label, w=1, down=0):
    with group(x, y + 22 * down):
        width = 182 * w
        rect(-width / 2, -85, width, 184, "1a1827", r=18)
        rect(
            -width / 2,
            -88,
            width,
            180,
            lg(10, -88, 0, 98, "af9f82", "eee0b9", "b3a586", "75554f", "433141"),
            r=15,
        )
        rect(
            11 - width / 2,
            -80,
            width - 22,
            129,
            lg(-5, -99, 9, 59, "fff1c2", "f2dfb7", "dad5b7", "fdf1ce"),
            r=15,
        )
        line(28 - width / 2, -75, width / 2 - 28, -75, "fff8d3", 5)
        line(28 - width / 2, 46, width / 2 - 25, 46, "cbbc9b", 3)
        text(label, 22 - width / 2, -8, 51 if len(label) == 1 else 39, "34354a", "mono", 650)
        if label in ("F", "J"):
            line(-16, 25, 14, 25, "978876", 6.9)
            line(-17, 21, 14, 21, "fff9d2", 5)
        if down:
            rect(-width / 2, -85, width, 154, "604246", 0.36 * down, 13)


def computer_keys(t):
    u = ramp(t, 16.28, 18.58)
    q = smooth(t, 16.53, 18.5)
    rect(0, 0, 1600, 800, "1e1a29")
    with camera(796 - 51 * u, 405 + 37 * u, 1.028 - 0.31 * q, -1.9 + 7.2 * u):
        rect(
            -457,
            -444,
            2940,
            1692,
            lg(-454, 32, 1883, 779, "69504b", "f7e4b9", "828589", "6e514c"),
            r=43,
        )
        rect(-416, -315, 2633, 1008, "242132", r=24)
        strokes = [(16.30, "K"), (16.52, "J"), (16.72, "L"), (17.08, "O"), (18.39, "K")]
        down = {k: max(bell(t, at, 0.063) for at, key in strokes if key == k) for k in "KJLO"}
        for j, row in enumerate(["1234567890-=", "QWERTYUIOP[]", "ASDFGHJKL;'↵", "ZXCVBNM,./"]):
            with layer(blur=(3.5 if j == 0 else 0.1) if j < 2 else 0):
                for i, k in enumerate(row):
                    x = 42 + 192 * (i - 3) + [-138, -79, 0, 113][j]
                    letter(
                        x + 57 * (k == "↵"),
                        344 + 188 * (j - 2),
                        k if k != "↵" else "Enter",
                        1.61 if k == "↵" else 1,
                        down.get(k, 0),
                    )
        letter(1617, 532, "Shift", 3.78)
        letter(300, 741, "", 7.8)
        for j, k in enumerate(["Alt", "Ctrl", "Home", "End", "Del"]):
            letter(1213 + j * 218, 741, k, 1.14)
        rise = anim(t, (16.51, 0), (16.83, 0.18), (17.07, 1), (17.28, 0.57), (17.59, 0.18), (18.23, 0))
        hand(
            t,
            918 - 21 * q,
            698 - 33 * rise,
            [
                (503 + 43 * u, 574 + 59 * q),
                (646 - 39 * q, 342 + 15 * down["J"] - 42 * rise),
                (825 - 36 * q, 347 + 15 * down["K"] - 70 * rise),
                (1022 - 115 * rise, 314 + 19 * down["L"] - 162 * rise + 15 * down["O"]),
                (1221 - 28 * q - 133 * rise, 365 - 10 * q - 32 * rise),
            ],
            scale=1.61 - 0.09 * q,
        )
    rect(0, 0, 1600, 800, lg(702, 0, 691, 712, "3e788e63", "21829000", "da894b22"))
    glow(410, 94, 643, "7cd6ea", 0.32)
    dust(t, 34)


def bright_idea(t):
    proud = t > 22
    u = ramp(t, 23.51 if proud else 18.37, 26.24 if proud else 21.05)
    r = bell(t, 23.87, 0.37)
    interior(t, -17 - 119 * u, 1.48, 8)
    s = 1.09 + 0.064 * u if proud else 1.61 - 0.26 * u
    x = 387 + 16 * u - 30 * r if proud else 288 + 27 * u
    y = 98 + 41 * u - 19 * r if proud else -42 + 120 * u
    if proud:
        with layer(blur=7), group(1691 + 105 * u, 68, -1.06, sy=1.06):
            dad(t, home_dad(t), blue=0.65)
    with group(x, y, s):
        boy(t, home_boy(t), lips("young", t), blue=1)
    glow(706, 527, 406, "66ddec", 0.17 + 0.04 * sin(t * 15))
    with layer(blur=4), group((1303 - 163 * u) if proud else (1133 + 110 * u), 587 - 6 * u, 1.83, -5):
        rect(-20, -127, 570, 553, lg(0, 9, 348, 42, "cdaf8e", "7f6563", "463140"), r=44)
        rect(31, -123, 473, 475, lg(50, -57, 279, -63, "755c56", "423544", "553b40"), r=27)
        for k in range(13):
            rect(54, -52 + 11 * k, 188, 7, "120f1f", 0.84, 4)
        line(-16, -96, -14, 166, "8fcfd8", 5)
        glow(-6, 19, 95, "8cbdec", 0.47)
    dust(t, 53, 41 * u)


def pointer(x, y, pressed=0):
    with group(x, y, 1.2 - 0.16 * pressed, -7):
        fill("M4 7L4 56L16 43L25 60L34 56L26 40L45 40Z", "122642", 0.58, 3)
        shape("M0 0L0 47L11 34L20 52L28 48L20 30L39 30Z", "fcf3d2", "0b233e", 3)


def accessible(x, y, r):
    with group(x, y, r / 28):
        rect(-29, -29, 58, 58, "294975", r=7)
        oval(-7, -18, 5, 5, "fffbd3")
        stroke("M-9-10L-4 4H12L18 17L21 14M-6-4H7M3 11Q-3 24-15 14Q-23 6-15-2", "fffbd3", 4.3)


def website(t):
    # A single-page hand-coded school page. Scroll to a route with a very
    # specific, confident claim. The page changes only once, after the concert.
    later = t > 60
    u = smooth(t, 20.62, 21.25) if not later else 1
    y = 0 if t < 24 else (-430 if later else -364)
    rect(-532, -313, 1064, 626, "114854")
    with clip((-512, -292, 1024, 586)):
        rect(-512, -292, 1024, 590, lg(-62, -291, 202, 251, "124155", "127778", "05304b"))
        rect(-448, -283, 898, 598, "f9edbc")
        with group(0, y):
            rect(-446, -132, 895, 1013, lg(-436, 47, 436, 251, "e1ddaa", "fff4c2", "f5e6ac"))
            rect(-415, -92, 828, 317, lg(-390, -72, 488, 202, "132c52", "265986", "12385e"))
            random = Random(857)
            for i in range(91):
                x1 = random.uniform(-392, 397)
                y1 = random.uniform(-83, 219)
                oval(x1, y1, 2.2, 2.4, "f8e9be", random.uniform(0.03, 0.8))
            for side in (-1, 1):
                with group(side * 349, -9, 0.63, 8):
                    star(0, 0, 46, "ffd350")
                    line(2, -45, -3, -87, "ffe695", 3)
                x0 = side * 357
                line(x0 - 11, 107, x0 + 21, 107, "ffd476", 4)
                for n in range(3):
                    x2 = x0 + 13 * n - 7
                    oval(x2, 120 - 16 * n, 6, 5, "fff3bf")
                    line(x2 + 5, 119 - 16 * n, x2 + 5, 92 - 16 * n, "fff3bf", 3)
            text("OAK HILL SCHOOL", 0, -33, 28, "a6e9e3", "sans", 700, "center", 5)
            text("Winter Concert", 0, 51, 84, "fff0c1", "book", 700, "center")
            text("Friday  •  7 PM", 0, 124, 49, "ffd76c", "book", 700, "center")
            text("Auditorium", 0, 180, 32, "fff0c1", "serif", 500, "center")
            text("Getting here", -349, 311, 48, "284458", "serif", 700)
            accessible(321, 294, 30)
            line(-343, 334, 352, 334, "bc9343", 3)
            # Tiny route illustration made in pencil on a sheet of paper.
            rect(-353, 355, 702, 185, "dfd29d", 1, 9)
            for j in range(12):
                line(-336 + 58 * j, 359, -336 + 58 * j, 534, "b8ad83", 1.5, 0.73)
            for j in range(4):
                line(-349, 383 + j * 41, 345, 383 + j * 41, "b8ad83", 1.5, 0.73)
            rect(-329, 395, 149, 100, "879591", r=5)
            for i in range(7):
                line(-326 + i * 24, 476, -326 + i * 24, 489, "fff2b1", 3)
            text("Parking", -255, 449, 32, "142a43", "sans", 700, "center")
            rect(-53, 371, 371, 135, "ce9961", r=4)
            rect(-45, 379, 139, 119, "f8df9a", r=2)
            rect(103, 379, 207, 119, "fbefc7", r=2)
            text("Gym", 23, 431, 35, "253d57", "sans", 700, "center")
            text("Hall", 199, 425, 32, "253d57", "sans", 700, "center")
            star(269, 414, 21)
            path = "M-174 446H-121V486H20V465H199V451"
            stroke(path, "ffffd8", 15)
            stroke(path, "23655a", 8)
            fill("M183 457L199 437L215 457Z", "23655a")
            accessible(-113, 481, 26)
            rect(-363, 552, 719, 91, "fff6c6", r=3)
            text("Gym ramp", -340, 611, 47, "183d55", "sans", 700)
            fixed = t >= 72.21
            tail = anim(
                t,
                (69.74, 0),
                (69.9, 1),
                (70.13, 2),
                (70.23, 3),
                (70.31, 5),
                (70.39, 6),
                (70.64, 8),
                (70.78, 10),
                (71.38, 10),
            )
            draft = t >= 69.84 and not fixed
            rect(-24, 562, 360, 71, "1d7458" if not (draft or fixed) else "a5402e", r=5)
            label = "Locks at 6" if (draft or fixed) else "OPEN"
            if draft:
                label = label[: int(tail)] + ("|" if (t * 3) % 2 > 1 else "")
            text(label, 156, 613, 46, "fff8d6", "sans", 700, "center", 1.4)
            if later and t < 72.21:
                rect(266, 654, 130, 55, "a3a793")
                outline(266, 654, 130, 55, "102836", 3)
                text("Save", 330, 695, 35, "162642", "sans", 700, "center")
        # The receding browser chrome is prominent on first viewing.
        rect(-453, -288, 907, 169, "a7afab")
        rect(-446, -279, 893, 42, "143d69")
        star(-417, -259, 12)
        text("Oak Hill  /  Student pages", -395, -247, 26, "f2f4df", "sans", 600)
        for k, v in enumerate(["−", "□", "×"]):
            rect(326 + 39 * k, -273, 34, 31, "d5d1b6")
            text(v, 343 + 39 * k, -250, 24, "243855", "text", 700, "center")
        for k, v in enumerate(["File", "Edit", "View", "Go", "Help"]):
            text(v, -423 + 91 * k, -204, 25, "1d3851", "text", 500)
        rect(-323, -187, 758, 51, "fbf6d9")
        text("school.local/~evan/concert.html", -303, -152, 25, "224561", "mono", 500)
        for dx, d in ((-414, 1), (-359, -1)):
            with group(dx, -159, d, sy=1):
                stroke("M-13 0H16M-3-10L-15 0L-3 11", "1c3d63", 5)
        if later:
            pointer(
                anim(t, (69, 178), (71.31, 229), (71.85, 301), (72.21, 351)),
                anim(t, (69, 179), (71.24, 170), (72.17, 245)),
                bell(t, 72.21, 0.07),
            )
        elif t < 24:
            pointer(
                349 - 541 * smooth(t, 21.37, 22.49) + 229 * smooth(t, 22.57, 23.6),
                -102 + 361 * smooth(t, 21.35, 22.6),
                bell(t, 22.44, 0.05),
            )
        else:
            pointer(
                anim(
                    t, (26, -266), (26.56, -189), (27.13, -105), (27.86, -43), (28.29, 70), (29.15, 237)
                ),
                anim(t, (26, 82), (26.5, 108), (27.23, 140), (27.94, 216), (28.21, 267), (29.42, 269)),
                bell(t, 27.86, 0.07),
            )
        # The single-field refresh drifts down the glass.
        for j in range(147):
            line(-520, -292 + j * 4, 520, -292 + j * 4, "042243", 0.85, 0.13)
        rect(-516, (t * 264) % 841 - 490, 1032, 75, "bfffe8", 0.035, 21, 17)
        rect(-516, -318, 1032, 621, radial(10, 0, 581, "bdfff400", "559eab11", "0a153775"))
        fill("M-592-302L-196-301L-537 158Z", "fbf7c6", 0.12)
        glow(-240, -150, 570, "68e4f1", 0.11 + 0.01 * sin(t * 14))
        if u < 1:
            rect(-516, -318, 1032, 621, "0b2639", (1 - u) * 0.48)


def monitor(t):
    rect(-693, -445, 1411, 977, lg(-534, -381, 279, 534, "ffcd91", "b29678", "674954", "544055"), r=87)
    outline(-666, -419, 1359, 904, "482f3f", 5, 0.67, 65)
    rect(-599, -395, 1198, 804, lg(26, -363, -6, 311, "d9c599", "a8957d", "efd7a3", "756057"), r=39)
    rect(-555, -350, 1110, 715, lg(42, -343, 147, 343, "443442", "361d2d", "836957"), r=38)
    rect(-540, -325, 1080, 654, "131b2b", r=39)
    with clip(
        "M-485-295Q0-311 485-295Q513-294 515-262Q529 12 515 259Q514 286 484 289Q0 305-485 289Q-512 284-515 259Q-533 0-515-264Q-513-294-485-295Z"
    ):
        website(t)
    for j in range(4):
        rect(278 + j * 41, 374, 29, 16, "2b2330", r=4)
        rect(278 + j * 41, 370, 27, 15, "dfc291", r=4)
    oval(505, 377, 9, 9, "71f378")
    glow(505, 377, 37, "78ff8c", 0.6)
    text("ORBIT", -484, 395, 28, "493842", "sans", 800, tracking=5)
    for j in range(23):
        rect(-656, -243 + j * 25, 36, 10, "594250", r=6)
        rect(638, -243 + j * 25, 36, 10, "4b3143", r=6)
    glow(49, 10, 868, "89e3de", 0.15)


def screen(t):
    later = t >= 60
    first = t < 24
    u = ramp(t, *((20.8, 23.76) if first else ((69.67, 72.75) if later else (25.81, 29.43))))
    interior(t, 131, 1.41, 9)
    if first:
        x, y, s, a = 784 - 7 * u, 404 + 14 * u, 1.022 + 0.221 * u, -4.31 + 2.12 * u
    elif later:
        x, y, s, a = 782 + 16 * u, 206 - 72 * u, 1.83 - 0.17 * u, 3.7 - 1.9 * u
    else:
        x, y, s, a = 820 - 36 * u, 346 - 176 * u, 1.35 + 0.39 * u, -2.5 + 2.23 * u
    with group(x, y, s, a):
        monitor(t)
    if first:
        with layer(blur=15), group(-632 - 141 * u, 462 + 126 * u, 1.83):
            boy(t, home_boy(t))
    glow(60, 401, 582, "f9a45b", 0.22)
    dust(t, 27)


def invitation(t):
    u = smooth(t, 30.45, 33.091)
    with camera(766 + 63 * u, 330 + 85 * u, 1.06 + 0.15 * u, 6 - 5 * u):
        r = Random(64)
        rect(-160, -164, 1960, 1245, lg(99, 189, 1466, 750, "482331", "8c3728", "b0582c", "4e1d2a"))
        for j in range(112):
            x, y = r.uniform(-281, 1611), r.uniform(-91, 876)
            line(
                x,
                y,
                x + 702,
                y + r.uniform(-42, 5),
                "3f1729" if j % 3 else "d77941",
                r.uniform(1, 6),
                0.36,
            )
        with group(840, 455, 4, 9):
            score_paper(t)
        with group(149, 289, 1.17, -27):
            for k in range(4):
                with group(-291 + 43 * k, 6 * k, 1, 1.6 * k):
                    rect(-304, -546, 690, 1088, "efd99f", r=5)
                    line(380, -540, 380, 530, "593039", 3)
            for j in range(8):
                for k in range(5):
                    line(-232, 94 * j + k * 11, 375, 94 * j + k * 11, "624034", 2)
        with group(1389, 214, 0.89, 30):
            rect(-34, -687, 68, 1142, "5f3040", 0.67, 9, 9)
            rect(-27, -693, 54, 1131, lg(-27, -23, 25, 0, "e26026", "ffc159", "d4832e", "9c2f2a"), r=5)
            shape("M-24 437L24 437L0 539Z", "d6a172", "652936", 2)
            fill("M-9 508H8L0 539Z", "272237")
        with group(771 + 31 * u, 363 + 4 * sin(t * 3), 1.983 + 0.04 * u, -7.8):
            pass_card(t, True)
    glow(769, 31, 913, "ffb255", 0.25)
    dust(t, 59, 72 * u)
