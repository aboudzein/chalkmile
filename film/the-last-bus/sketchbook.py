"""The engineer's notebook. The pencil and the mark it makes share one path."""

from math import atan2, cos, degrees, sin, tau
from random import Random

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
    oval,
    poly,
    ramp,
    rect,
    ring,
    shape,
    smooth,
    stroke,
)

GRAPHITE = "313143"


def paper():
    rng = Random(87)
    # The split rings carry a second reflection from the monitor.
    rect(94, -191, 1234, 1432, "091427", 0.75, 34, 31)
    rect(71, -193, 1231, 1418, "0c2838", r=33)
    rect(73, -176, 1220, 1361, "326068", r=25)
    for x in range(126, 89, -7):
        rect(x, -161, 1150, 1185, "6f5650", r=21)
        rect(x - 3, -162, 1151, 1186, "c4a47a", r=21)
    rect(
        89,
        -192,
        1154,
        1239,
        lg(96, 170, 1122, 463, "928575", "c69969", "f3d79e", "efd69c", "ce9561", "8e674f"),
        r=16,
    )
    with clip((92, -125, 1126, 1146)):
        for x in range(182, 1234, 42):
            line(x, -124, x, 991, "45576a", 1.55, 0.24)
        for y in range(-89, 1060, 42):
            line(128, y, 1260, y, "41556a", 1.55, 0.25)
        line(212, -118, 212, 904, "b44638", 3, 0.52)
        for _ in range(710):
            x, y = rng.uniform(121, 1222), rng.uniform(-75, 990)
            line(
                x,
                y,
                x + rng.uniform(1, 13),
                y - rng.uniform(0.1, 1.6),
                "503d37",
                rng.uniform(1, 2),
                rng.uniform(0.03, 0.13),
            )
        ring(390, -93, 260, 258, "a86335", 9, 0.24)
        ring(401, -97, 262, 258, "99502a", 3, 0.31)
        stroke("M270 144Q332 177 421 162", "9d562f", 5, 0.21)
        oval(477, 176, 8, 7, "a85a2f", 0.29)
        oval(461, 192, 4, 3, "864325", 0.44)
    for j in range(-1, 10):
        y = 108 * j + 30
        oval(133, y + 5, 17, 22, "886547")
        oval(133, y, 16, 18, "192033")
        for v in (y - 7, y + 5):
            with group(0, v):
                wire = "M85 28C-28-4 98-67 132-3"
                with group(-7, 11):
                    stroke(wire, "0d1527", 13, 0.73, 4)
                stroke(wire, "0a1120", 13)
                stroke(wire, lg(42, -23, 131, 7, "486576", "b1c5b7", "375368", "ffdd92", "8e6b56"), 8)
                stroke("M69-27L84-29", "f5f0c8", 4, 0.85)


def diagram():
    # A route traced through a graph. A crossed-out hypothesis, one missing link.
    for path in (
        "M355 369L463 254L633 283L686 191",
        "M441 507Q539 461 574 414L639 287",
        "M436 507L626 582L748 532",
        "M350 364L442 510L570 612L440 676L296 635",
        "M283 275Q364 256 458 247M708 187L902 152L943 224",
        "M625 586L669 722L801 719L894 607",
    ):
        stroke(path, GRAPHITE, 4.1, 0.69)
        with group(2, 4):
            stroke(path, "49414b", 1.7, 0.36)
    for x, y in [
        (352, 364),
        (440, 504),
        (462, 251),
        (286, 277),
        (633, 286),
        (574, 414),
        (695, 185),
        (625, 584),
        (748, 532),
        (571, 611),
        (443, 679),
        (301, 635),
        (668, 722),
        (798, 720),
        (893, 614),
        (902, 152),
        (938, 229),
    ]:
        oval(x, y, 16, 16, "dfbe8a")
        ring(x, y, 16, 15, GRAPHITE, 5, 0.91)
        oval(x - 3, y, 10, 12, GRAPHITE, 0.88)
        ring(x - 3, y - 2, 15, 17, GRAPHITE, 2.5, 0.54)
    stroke("M284 334L357 360L438 500L572 414M539 419L574 414L558 443", GRAPHITE, 7, 0.89)
    stroke("M284 341L350 364L435 509L580 418", "7d5245", 3, 0.7)
    # Old red editing pencil on the rejected branch.
    stroke("M468 265L622 291M450 189L497 159M454 157L487 195", "953835", 5, 0.74)
    stroke("M397 367L420 405M386 371L412 410", "9d4338", 7, 0.82)
    for x, y in ((619, 412), (660, 411), (703, 410), (747, 406)):
        line(x, y, x + 18, y - 2, GRAPHITE, 5.5, 0.88)
    # A tiny folded boat in the margin, like the one on Sami's drawing.
    with group(300, 554, 0.64, -13):
        stroke(
            "M-79-65L-20-44L-34-81L3-109L32-54L98-72L48-11L-34-8ZM-21-44L7-107L10-37L36-55M-64-61L4-35L70-63",
            GRAPHITE,
            4.6,
            0.71,
        )
        stroke("M-79 2L26-2M-23 12L88 5", GRAPHITE, 3, 0.56)
    with group(830, 398, 1, 9):
        stroke("M-31-29C-37-78 42-76 30-31C27-18-1-15-1 14", GRAPHITE, 10, 0.96)
        stroke("M-36-35C-36-61-3-78 18-63M6-11L-6 17", GRAPHITE, 3, 0.83)
        oval(0, 46, 7, 8, GRAPHITE)
        ring(1, 45, 7, 8, GRAPHITE, 3, 0.71)


def mark(u):
    # Traverse a little past a full turn, with the pressure falling off on the return.
    angle = tau * (1.096 * u - 0.158)
    return 825 + 102 * cos(angle) + 4 * sin(2 * angle) - 16 * u, 396 + 101 * sin(angle) - 11 * cos(
        angle
    ) + 7 * u


def pencil(t):
    # Right hand in a three-point grip. Thumb is in front of the hexagonal barrel.
    edge = "4a2830"
    shape(
        "M236 19Q277-84 414-91Q579-159 751-67L976 0L1124 590L775 569Q627 566 531 447Q370 381 377 271L286 208Q218 202 201 134Q188 71 236 19Z",
        lg(269, 81, 656, 451, "f8b08c", "c17465", "985564", "573044"),
        edge,
        5,
    )
    fill("M251 96Q327 83 410 122Q600 273 722 238L714-58L311 35Z", "6e3744", 0.79)
    stroke("M219 115Q248 179 301 161L470 128M489 248Q406 269 374 230", "8e4e4f", 6, 0.83)
    stroke("M207 108Q194 171 274 200L329 210M371 301Q386 357 450 383", "ffbe95", 6, 0.72)
    # Bent index finger above the pencil.
    shape(
        "M938 117Q796-57 601-115L414-183Q331-210 296-190Q240-171 185-104Q141-60 158-22Q170 6 219 13L285 0L350-47L427-22L677 63Z",
        lg(229, -169, 299, 33, "ffe2bc", "ffbc97", "e59677", "a35e60"),
        edge,
        5.5,
    )
    fill("M182-48Q226-109 300-139L355-160L402-136L308-147L227-92Z", "ffe5bd", 0.58)
    stroke("M288-187Q342-211 414-181L583-125M176-95L216-134", "fff0ca", 7, 0.79)
    stroke(
        "M279-123Q306-151 328-155M290-116L322-138M423-106Q453-141 471-139M444-106L469-124",
        "b26857",
        4,
        0.76,
    )
    # Amber paint worn through at the facets. It is the pencil beside his badge.
    shape(
        "M0 0L103-28L1193-27L1200 23L100 26Z",
        lg(0, -27, 1, 27, "fcc571", "d27c3d", "b94e30", "712e2f"),
        "502836",
        3,
    )
    fill("M102-8H1181L1186 8L99 8Z", "f09d45")
    line(108, -23, 925, -22, "ffe599", 3.4)
    fill("M0 0L108-27L98-8L116 2L100 9L109 25Z", lg(56, -14, 58, 23, "ffcf91", "e8ae70", "a55a40"))
    fill("M-1 0L37-10L31-2L38 9Z", "172238")
    stroke("M116-12L147-16M133 1L140 1M166-19L171-16", "ffe39f", 3.3, 0.79)
    with group(0, 3.2 * bell(t, 3.28, 0.095)):
        # A small change of grip as the stroke ends.
        thumb = "M1046 628Q848 414 706 265Q561 134 409 17Q361-26 275-42Q226-47 197-8Q171 36 202 85Q231 138 299 166L460 247Q493 372 559 431L669 566L837 736Z"
        with group(5, 10):
            fill(thumb, "26192a", 0.67, 14)
        shape(
            thumb, lg(267, -38, 226, 197, "ffd3ae", "f3ad90", "eb997e", "b6736a", "894f52"), edge, 5.3
        )
        with clip(thumb):
            fill("M164 49Q238 117 343 122L427 210L467 247L427 276L263 200L196 107Z", "b96a6a", 0.54)
            fill("M186 5Q266-38 339-14L395 22L484 45L248-98Z", "ffe3b8", 0.56)
            fill("M297 110L390 144Q422 145 523 196L493 183L436 127L356 108Z", "ffb890", 0.52)
            stroke("M195-5Q218-54 290-37Q365-18 436 44L622 188", "ffdfa8", 9, 0.87)
            stroke("M320 153Q393 150 400 71M342 171Q401 157 416 101", "bf7768", 4, 0.73)
        nail = "M211 1Q211-13 231-19Q260-30 310-5Q327 15 302 53Q279 84 241 61Q203 44 211 1Z"
        shape(nail, lg(232, -16, 268, 67, "ffdeba", "f5b4a1", "cd897c"), "b16a5b", 3.5)
        fill("M212 3Q203 36 239 57L258 63Q221 31 235-18Z", "ffdfbd", 0.82)
        stroke("M216-4Q234-29 280-11", "fff2d6", 5, 0.81)


def pencil_pose(t):
    # Ease into the stroke and let the tip hang in the air at Mark's question.
    progress = 0.42 * ramp(t, 2.715, 3.373) + 0.58 * smooth(t, 2.715, 3.373)
    lift = smooth(t, 3.384, 3.654)
    x, y = mark(progress)
    return progress, lift, (x + lift * 72, y - lift * 94)


def sketchbook(t):
    travel = ramp(t, 2.68, 3.67)
    progress, lift, tip = pencil_pose(t)
    rect(0, 0, 1600, 800, lg(0, 52, 1550, 96, "3a2930", "825345", "483739", "151d2c"))
    with camera(788 + 69 * travel, 393 - 22 * travel, 1 + 0.063 * travel, -10.6 + 3.9 * travel):
        with layer(blur=6), group(1025, -209, 1.07, 9):
            rect(0, 0, 1007, 1223, "132435", r=44)
            for j in range(7):
                for i in range(6):
                    x, y = i * 142 + j * 25, 113 * j
                    rect(x, y, 123, 102, "060f1b", r=14)
                    rect(x + 1, y, 119, 94, "29394a", r=13)
                    line(x + 53, y + 43, x + 76, y + 43, "859493", 7)
        paper()
        diagram()
        if progress > 0:
            points = [mark(i / 92) for i in range(int(progress * 92) + 1)] + [mark(progress)]
            stroke(poly(points, False), GRAPHITE, 7.3, 0.94)
            with group(2, -3):
                stroke(poly(points, False), GRAPHITE, 2.6, 0.63)
        x, y = tip
        a = degrees(atan2(52 - y, 1498 - x)) - 7 - 7 * lift
        with group(x - 7 * lift, y + 6 * lift, 1, a + 16):
            oval(466, 114, 422, 188, "582f34", 0.31, 46)
            oval(565, 267, 337, 102, "352236", 0.53, 26 + 18 * lift)
            stroke("M0 0L310 56", "362535", 15, 0.65 - 0.41 * lift, 6 + 17 * lift)
        with group(x, y, 1 + 0.05 * lift, a):
            pencil(t)
    glow(607, 223, 439, "ffb550", 0.14)
    glow(1508, 21, 535, "8fdccf", 0.23)
    rect(
        0,
        0,
        1600,
        800,
        lg(0, 580, 1484, 164, "07172db0", "0c152b17", "11192a00", "18102c0f", "0a142a9a"),
    )
