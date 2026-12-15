"""Drawings that recur across Evan's memory, from a lapel to a place card."""

from math import cos, pi, sin

from ink import (
    clip,
    fill,
    glow,
    group,
    lg,
    line,
    oval,
    poly,
    rect,
    shape,
    stroke,
    text,
)

from .cast import flannel


def star(x, y, r, paint="e59c36", edge="793d35", angle=-7):
    # The little pencil star that Evan draws on his page, in the audience,
    # then on the back of his ID card years later.
    points = []
    with group(x, y, r / 50, angle):
        for k, s in enumerate([55, 23, 54, 24, 54, 20, 49, 24, 58, 22]):
            a = k * pi / 5
            points.append((s * sin(a), -s * cos(a)))
        path = poly(points)
        shape(path, paint, edge, 3.6)
        with clip(path):
            for i in range(22):
                line(-62, 54 - 6 * i, 56, 79 - 6 * i, "fff3aa" if i % 3 else edge, 2, 0.38)
        stroke("M-39 -10L-10 -14L-3 -39L6 -9L31 -8", "ffefb2", 4, 0.82)
        stroke("M-10 27L-32 47L-21 6L-60 -17", "752d37", 2.4, 0.84)


def pass_card(t, held=False):
    """The card taped to the armrest. Re-drawn lettering, no computer type."""
    rect(-238, -110, 485, 237, "241324", 0.55, 6, 9)
    with group(0, 0, 1, -2.2):
        rect(
            -250, -125, 500, 246, lg(-195, -123, 165, 129, "c89269", "ffedc5", "ffe6a7", "d38c4a"), r=6
        )
        rect(-242, -118, 484, 230, lg(-44, -94, 104, 113, "fff0c6", "eed49d", "f4daa1"), r=5)
        with clip((-242, -119, 484, 231)):
            for j in range(12):
                line(-246, -99 + 20 * j, 243, -100 + 20 * j, "779299", 1.5, 0.34)
            line(-212, -124, -209, 110, "d97f5f", 1.6, 0.68)
            # Notebook creases.
            fill("M-31-125L-24 116L-2-6L-5-97Z", "fff6cf", 0.33)
            fill("M152 86L241 19L243 106H156Z", "ca925f", 0.26)
        star(-159, -26, 46)
        with group(-33, -32, 1, -2):
            blue = "28355d"
            for dx in [-60, 113]:
                with group(dx, 0, 1, -3 if dx < 0 else 3):
                    stroke("M0-37L2 47Q63 41 57-3Q53-37-5-41", blue, 10)
                    stroke("M4-31Q57-29 56 2Q54 36 9 45", blue, 2)
            stroke("M16 45L45-43L85 41M35 19L70 16", "27345c", 10)
        stroke("M-99 27Q19 10 158 22", "ae453a", 3.1)
        text("FRONT ROW", -5, 77, 39, "654042", "Chalkboard SE", 700, "center", 3)
        # Two bars of a made-up melody.
        for x, y in [(165, -54), (197, -72), (192, -9)]:
            with group(x, y, 1, 13):
                oval(0, 0, 8, 6, "6f4750")
                line(6, -1, 6, -29, "6f4750", 3)
        line(164, -82, 203, -104, "6f4750", 4.5)
        if held:
            return
        for a, x, y in [(-39, -224, -91), (-32, 219, 92)]:
            with group(x, y, 1, a):
                rect(-64, -22, 134, 44, "ffdfad", 0.59, 2)
                line(-54, -20, 66, -20, "fff8d6", 2, 0.73)
                line(-58, -16, 40, -16, "fffce1", 1.9, 0.6)
                for i in range(13):
                    line(-68, -18 + 3 * i, -60, -18 + 3 * i, "fff1b3", 2.5, 0.49)


def rose(t):
    # Single garden rose. Stem tucked under the flyer, the paper opens into
    # a loose cone. Head at (0, 0), stem points down and left.
    stroke("M-219 379Q-129 208-60 117Q-37 81-16 30", "162936", 16)
    stroke(
        "M-219 379Q-129 208-60 117Q-37 81-16 30",
        lg(-175, 309, -30, 77, "465738", "7d9952", "64823c"),
        10,
    )
    for x, y, a in [(-56, 118, -82), (-32, 76, 32), (-78, 151, 68)]:
        with group(x, y, 1, a + 2.9 * sin(t * 2)):
            shape(
                "M0 0Q-8-54 58-89Q46-65 51-42Q48-16 0 0Z",
                lg(5, -59, 39, -8, "a1b967", "467554", "24373c"),
                "152331",
                3,
            )
            stroke("M1-1Q28-19 49-73M24-29L21-46M25-29L39-33", "bab572", 2.9, 0.64)
    with group(0, 0, 1, 27 + sin(t * 3)):
        fill("M-8 53L-41 43L-82 2L-46 8L56-4L79-14Q67 15 23 39Z", "435a37")
        shape(
            "M-6 46C-49 39-54 12-60-3Q-94-54-52-48Q-35-76 3-64Q43-79 51-49Q84-53 66-11Q55 38-6 46Z",
            lg(0, -59, 6, 53, "fff7ae", "ffc452", "fb7231", "962a36"),
            "682436",
            4,
        )
        fill(
            "M-62-35Q-45-63-9-46Q-54-34-38-11Q-63-5-62-35M-34-10Q-10-15 12-27Q18-46-10-44Q33-55 26-14Q-13 12-34-10",
            "cf4230",
        )
        stroke("M-43-26Q-22-49 6-36Q-19-39-12-26Q8-19 28-43", "b7422d", 5)
        fill("M-2 8Q22-3 38-39L64-44Q56-30 50-3Q31 15-2 8Z", "ffef8c")
        fill(
            "M-69-31Q-41-14-13 12Q14 12 32 6Q12 29-9 31Q-55 29-69-31",
            lg(-15, -28, 5, 27, "fff295", "fb8b35", "d94034"),
        )
        stroke("M-66-37Q-47-26-19-2M-28-56Q-4-68 19-55M24-24Q41-49 58-46", "fff5b7", 6)
        glow(-20, -20, 113, "ffb92d", 0.44)
    shape(
        "M-231 361L-195 92L-122 118L-50 177L22 195L-176 397Z",
        lg(-182, 129, -44, 230, "cf946c", "ecc896", "87635c", "eab879", "fff0b8"),
        "4e3541",
        3,
    )
    fill("M-226 341L-189 123L-163 159L-195 235L-90 182L14 199Z", "d5aa85", 0.69)
    fill("M-198 92L-203 222L-39 186L-26 172L-62 118L-75 186Z", "fdf0c2", 0.73)
    stroke("M-223 324L-139 362M-222 333L-151 375", "b44332", 7)


def legs():
    # A side view of a seated figure. The shoes sit on the footplate,
    # the pockets and lap are partly concealed by the near wheel.
    shape(
        "M125 826L607 858Q684 872 674 978L676 1177L552 1189L480 1045L123 1051Z", "152336", "101426", 7
    )
    shape("M551 1164L688 1157Q697 1189 766 1224L774 1260L573 1267L534 1238Z", "492938", "0d1726", 6)
    shape(
        "M-132 855Q43 916 105 893L471 868Q575 861 602 959L603 1208L432 1212L382 1053L-85 1034Z",
        lg(21, 865, 217, 1199, "3c4456", "304052", "152539", "111928"),
        "071425",
        8,
    )
    fill("M137 930L457 912L513 935L506 972L552 1034L404 979L198 992Z", "78919b", 0.28)
    stroke("M518 951L499 975L523 1014M580 1115L538 1155L588 1166M424 1117L470 1148", "111b2f", 7, 0.83)
    shape(
        "M446 1187L582 1185Q591 1230 671 1248Q695 1266 680 1288H470L435 1268Z",
        lg(502, 1192, 516, 1294, "754432", "61352d", "362230"),
        "0c1526",
        6,
    )
    line(483, 1274, 677, 1274, "c88056", 5, 0.81)
    for j in range(4):
        line(554 + j * 14, 1228 + j * 9, 583 + j * 10, 1209 + j * 11, "c28c67", 7)


def resting_hand(t, coat=False):
    with group(152, 654, 1, -5 + sin(t * 1.8) * 0.69):
        sleeve = "M-351-5L-218-29L-163-39L-3-29L43-35L72 86L-241 119Q-343 108-351-5Z"
        with clip(sleeve):
            if coat:
                rect(
                    -373,
                    -84,
                    510,
                    250,
                    lg(-190, -53, -224, 113, "99b6ad", "394d58", "132337", "0c172a"),
                )
            else:
                flannel(-359, -92, 480, 290)
            fill(
                "M-308-55L-274 31L-240 10L-149 52L-75 14L-102 56L59 87L-242 139L-366 101Z",
                "0c1629",
                0.36,
            )
        stroke(sleeve, "101528", 6)
        stroke("M-324-11L-215-28L-158-39L-20-27", "ffce86", 5, 0.73)
        skin = "M5-18L99-8Q139-28 177-13L237 9L251 40Q265 71 242 77L224 77Q224 99 202 103L177 103Q167 111 148 102Q134 118 94 97L62 68L7 73Z"
        shape(skin, lg(146, -22, 196, 108, "ffc27c", "dc8255", "b25944", "77404a"), "381d31", 4.5)
        stroke("M218 72L209 41L175 18M185 94L169 53L146 38M147 97L124 65L100 59", "73313b", 4)
        fill("M94 28Q131 50 156 56L177 89L156 82L135 64L105 64Z", "bd664e")
        shape(
            "M121 43L133 33L159 50L166 66L152 71L146 61Z",
            lg(139, 36, 165, 65, "bd772c", "fff9b1", "ac6526"),
            "73412d",
            2,
        )
        stroke("M105-6Q143-21 173-8L208 6M232 21L244 46", "ffe39d", 6, 0.83)
        with group(14, 23, 1, -9):
            rect(-42, -69, 91, 138, "152336" if coat else "432337", r=7)
            rect(
                -36,
                -66,
                76,
                125,
                lg(10, -61, 8, 56, *(["58747d", "233649"] if coat else ["a75835", "662933"])),
                r=6,
            )
            line(-22, -58, -22, 54, "f4b870", 2, 0.66)
            oval(14, 23, 9, 8, "131928")
            oval(14, 19, 7, 7, "b68f6c")
