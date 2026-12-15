"""Insert shots from Maya's point of view. Only the information she can see."""

from ink import (
    camera,
    fill,
    glow,
    group,
    layer,
    lg,
    line,
    north,
    outline,
    oval,
    ramp,
    rect,
    ring,
    setpiece,
    shape,
    smooth,
    stroke,
    text,
)
from rain import office


def icon_house(x, y):
    with group(x, y):
        fill("M0-72L78-12V62H-78V-12Z", "173d47")
        stroke("M-88-6L0-77L88-6M-69-9V62H68V-9", "9bddc9", 6)
        fill("M-17 62V7H17V62Z", "77ad9e")
        north(0, -26, 17, "ffdf95")
        for i in [-41, 42]:
            rect(i - 10, 8, 20, 23, "ffdd95", r=2)


def bezel():
    rect(-41, -37, 1344, 840, "08131e", r=33)
    outline(-39, -36, 1340, 836, "67828b", 3, r=33)
    rect(0, 0, 1261, 768, lg(0, 0, 1194, 689, "143a47", "122f3e", "112436"), r=3)
    rect(0, 0, 1261, 87, "163e4d")
    north(49, 43, 24, "ffc876")
    text("NORTHSTAR", 89, 52, 25, "ffe4aa", "sans", 650, tracking=6)
    line(319, 24, 319, 61, "7c9b9c", 1.7)
    text("Placement desk", 350, 54, 28, "afd2ce", "sans", 500)
    text("19:48", 1190, 54, 29, "dfebdd", "mono", 400, "right")
    # Physical note left by the day shift.
    with group(-77, 465, 1, -9):
        rect(-3, 2, 152, 159, "0b1121", 0.41, blur=4)
        rect(0, 0, 151, 154, lg(0, 12, 10, 155, "dda359", "ffd984", "d79750"))
        rect(0, 0, 151, 22, "a07043", 0.4)
        for j, txt in enumerate(["One", "family,", "one room."]):
            text(txt, 12, 62 + 32 * j, 27, "55362f", "Bradley Hand", 550)
    glow(467, 137, 434, "549aaf", 0.12)


def listing(t):
    # A cited search suggestion. The desk log lives in a separate source.
    text("FAMILY OF THREE", 109, 168, 25, "a7cecb", "sans", 650, tracking=5)
    text("Harbor House", 102, 265, 87, "eff8e8", "sans", 580)
    k = smooth(t, 45.35, 46.06)
    with group(0, (1 - k) * 21), layer(k):
        rect(101, 313, 1024, 201, lg(128, 323, 1060, 585, "215156", "163d48"), r=18)
        outline(101, 313, 1024, 201, "569388", 2, r=18)
        with group(210, 414, 0.8):
            icon_house(0, 0)
        line(317, 352, 317, 476, "92c8ae", 2, 0.7)
        text("Room 6", 364, 401, 55, "e7f9e5", "sans", 600)
        text("Sleeps three", 366, 461, 40, "c4e0d3", "sans", 500)
        q = smooth(t, 47.27, 47.56)
        rect(837, 374, 252, 75, "95efd0", 0.11 + 0.15 * q, r=39)
        oval(871, 410, 9, 9, "95efbd")
        text("Available", 898, 425, 36, "b0fbd0", "sans", 600)
    text("Room list", 113, 585, 30, "bdded5", "sans", 500, a=k)
    text("19:42", 278, 586, 30, "c0e4d5", "mono", 400, a=k)
    rect(861, 545, 257, 65, "336171", 0.61, r=9)
    text("Desk notes", 887, 588, 30, "b7dad6", "sans", 550)
    stroke("M1084 566L1095 579L1084 591", "abd5c9", 3)
    p = smooth(t, 49.11, 50.15)
    with group(1072 - 54 * p, 665 - 79 * p, 1, -16):
        shape("M0 0L2 43L13 31L22 47L29 43L20 25L37 25Z", "fff3cf", "0c1c2b", 2)


def hold(t):
    rect(84, 130, 1075, 540, "0b1d2b", 0.48, r=20, blur=9)
    rect(70, 121, 1092, 527, lg(80, 116, 974, 695, "254250", "142737"), r=20)
    outline(70, 121, 1092, 527, "4c686e", 2, r=20)
    line(110, 233, 1116, 233, "608385", 2, 0.9)
    text("Night desk", 124, 195, 43, "f9f3dd", "sans", 600)
    text("19:46", 1106, 195, 36, "fbebc3", "mono", 450, "right")
    text("Harbor House", 122, 309, 38, "c6d9d5", "sans", 500)
    text("Room 6", 120, 414, 84, "f8f5de", "sans", 580)
    k = smooth(t, 52.51, 53.24)
    rect(727, 328, 373, 102, "ffb967", 0.16 + 0.08 * k, r=16)
    oval(782, 379, 14, 14, "ffb768")
    glow(782, 379, 54, "ffad56", 0.4 + 0.25 * k)
    text("ON HOLD", 816, 399, 50, "ffca7d", "sans", 680, tracking=2.8)
    line(127, 472, 1106, 472, "59777a", 1.5)
    text("Held for", 126, 557, 40, "bed2cf", "sans", 500)
    text("—", 422, 557, 43, "fbebcc", "sans", 500)
    h = smooth(t, 53.54, 54.24)
    with group(1028 - 414 * h, 453 + 98 * h, 1, -11):
        shape("M0 0L2 43L13 31L22 47L29 43L20 25L37 25Z", "fff3cf", "0c1c2b", 2)


def over_shoulder():
    # Out-of-focus rim of Maya's shoulder, her dark hair and headset.
    with layer(blur=18):
        fill(
            "M1427-119Q1342 86 1487 359L1479 549L1164 712L1083 900L1697 937L1681-104Z",
            lg(1391, 323, 1585, 143, "382532", "161524", "0b1522"),
        )
        stroke("M1429-47Q1311 87 1473 354", "ad7953", 15, 0.55)
        fill(
            "M1468 557L1127 739L1046 893H1632V462Z",
            lg(1280, 644, 1560, 810, "2d555d", "131e2c", "0e1423"),
        )
        stroke("M1552 47Q1342-55 1356 195L1399 323L1456 292", "101c2a", 25)
        oval(1476, 254, 104, 148, "091321")
        ring(1468, 251, 95, 134, "315661", 14)
        stroke("M1473 328Q1470 617 1178 531", "0a1c2a", 18)
        oval(1181, 531, 35, 24, "0c1928")
        glow(1163, 539, 44, "ff8559", 0.51)


def desk(t):
    second = t > 51
    u = ramp(t, 52, 55.5) if second else ramp(t, 44.9, 50.25)
    office(t)
    with (
        camera(
            771 - 53 * u,
            395 - 14 * u,
            1.075 + 0.04 * u if not second else 1.115 + 0.035 * u,
            -1.7 if not second else -0.48,
        ),
        group(104, 55, 0.92),
    ):
        setpiece(plate, offset=-110, oy=-43)
        if second:
            k = smooth(t, 51.99, 52.46)
            with layer(1 - k * 0.82):
                listing(t)
            with group(0, 86 * (1 - k)), layer(k):
                hold(t)
        else:
            listing(t)
        glow(1052, 247, 616, "fff194", 0.08)
        for y in range(0, 769, 4):
            line(0, y, 1260, y, "8bc8d2", 0.79, 0.052)
        rect(0, 0, 1260, 769, lg(30, 0, 1160, 290, "a2e8b820", "bceee000", "f3f8cc0b"))
    setpiece(over_shoulder, offset=29 * u)
    glow(1311, 181, 399, "ff955e", 0.23)


def plate():
    # The static plate is positioned in a positive-quadrant buffer.
    with group(110, 43):
        bezel()
