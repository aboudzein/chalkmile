"""A match cut from the send icon to a fingertip. Yesterday she presses the key. Tonight she hesitates."""

from math import cos, radians, sin

from ink import (
    bell,
    camera,
    clip,
    fill,
    glow,
    group,
    layer,
    lg,
    oval,
    radial,
    ramp,
    rect,
    setpiece,
    shape,
    smooth,
    stroke,
    text,
)

INK = "141424"


def back():
    rect(0, 0, 1600, 800, lg(0, 0, 0, 740, "0c2236", "21546b", "19334c", "0d1c2e"))
    for x, y, w, col in [
        (217, 105, 71, "fcaf59"),
        (422, 170, 71, "51adc2"),
        (133, 211, 40, "ffd37c"),
        (1273, 348, 124, "6c9fac"),
        (583, 192, 22, "5b9bda"),
        (1492, 85, 57, "f49258"),
        (920, 203, 84, "2f7f97"),
        (1235, 96, 33, "fff4bb"),
        (347, 258, 52, "e5d580"),
    ]:
        oval(x, y, w, w, col, 0.24, 9)
        glow(x, y, w * 3.5, col, 0.31)
    glow(280, 89, 345, "db9a58", 0.38)
    with layer(blur=14):
        rect(-10, 306, 1622, 231, "173c4c")
        rect(-16, 386, 1633, 63, "071424")
        for x in range(-10, 1800, 211):
            with group(x, 366, 0.58):
                key("", False)
        for x in range(-120, 1800, 248):
            with group(x, 463, 0.71):
                key("", False)
    glow(462, 352, 230, "91d3cf", 0.20, 76)


def key(letter, enter):
    # Double-shot keycap, with a recessed top and an edge catching the screen.
    with group(0, 0, 1 if enter else 0.509, sy=1):
        shape(
            "M-277 44L-351 144Q-361 168-335 171L337 168Q358 167 351 141L277 38Z",
            lg(-311, 22, 351, 157, "10293b", "183143", "0b142a", "07101a"),
            "07101c",
            8,
        )
        shape(
            "M-306-23Q-309-45-273-60L-247-72L250-86Q285-85 302-64L323-37Q339-18 338 16L350 129Q354 150 329 150L-329 152Q-354 152-349 125Z",
            lg(
                -334,
                8,
                342,
                117,
                *(
                    ["3f958c", "204855", "124958", "265d64", "14253b"]
                    if enter
                    else ["34495c", "102136", "112335", "0d192e", "070f1c"]
                ),
            ),
            "081326",
            4,
        )
        top = "M-303-52L-267-104Q-258-123-228-123L229-127Q254-127 263-109L307-46Q316-34 293-25Q-4-8-296-18Q-324-19-303-52Z"
        shape(
            top,
            lg(
                -5,
                -128,
                -6,
                -9,
                *(
                    ["6ac1ad", "4aa698", "52b7a6", "8ee8c9"]
                    if enter
                    else ["366374", "234151", "2b5264", "376777"]
                ),
            ),
            "183c4c",
            3.7,
        )
        stroke(
            "M-301 -35L-254-103Q-248-113-221-114L223-119Q244-119 249-110L299-45",
            "c0efcf" if enter else "70b5c3",
            4,
            0.68,
        )
        front = "M-300-16Q-120-8 282-23Q311-24 314-6L331 127Q331 141 319 141L-320 144Q-341 146-336 121L-321 0Q-318-16-300-16Z"
        fill(
            front,
            lg(
                23,
                -16,
                21,
                142,
                *(
                    ["479188", "366a72", "234659", "162b42"]
                    if enter
                    else ["203647", "193041", "0b1b30", "091229"]
                ),
            ),
        )
        stroke(
            "M-320 12Q-318-18-296-16Q21-9 292-23Q308-24 313-9",
            "c6ffeb" if enter else "619399",
            4.9,
            0.65,
        )
        stroke("M-332 112L-318 6M314-1L325 74", "f7b773", 2.9, 0.27)
        stroke("M-327 143L316 141", "060d20", 5, 0.73)
        stroke("M-318 137L311 136", "86c0c4", 1.8, 0.43)
        if enter:
            # Readable even at the smallest web size.
            text("enter", -224, 83, 75, "d4ffe5", "mono", 500, tracking=4)
            stroke("M211 25V65H86M120 32L86 65L120 98", "cdffe4", 13)
            glow(145, 66, 135, "6bcabe", 0.18, 54)
        elif letter:
            with group(0, 0, 1 / 0.509, sy=1):
                text(letter, -61, 85, 68, "819fab", "mono", 500)
    if enter:
        glow(56, -10, 344, "7ce5cf", 0.18, 29)


def keys(drop=0):
    rect(-100, 618, 1830, 266, "050c1b")
    with group(746, 590 + drop):
        key("", True)
    for i, x in enumerate((196, 1290, 1650, -166)):
        with group(x, 590):
            key(("’", "", "", ";")[i], False)
    with layer(blur=8.2):
        for j in range(5):
            with group(84 + 428 * j, 863, 1.15):
                key("", False)


def pad(curl=0, lit=1):
    """Near side of the distal phalanx. Origin at the center of the fleshy pad."""
    # Bend about the crease between the distal and middle phalanges.
    # One continuous silhouette keeps the skin intact through flexion.
    co, si = cos(radians(curl)), sin(radians(curl))

    def joint(x, y):
        return f"{233 + x * co - (y + 107) * si:.3f} {-108 + x * si + (y + 107) * co:.3f}"

    top = f"M-128-82 Q-132-129-89-163Q-45-197 61-203L146-211C176-214 213-206 {joint(69, -204)} Q{joint(192, -192)} {joint(250, -203)} Q{joint(273, -209)} {joint(309, -195)} L{joint(721, -92)}"
    under = f"L{joint(722, 53)} Q{joint(410, 56)} {joint(321, 32)} Q{joint(266, 16)} {joint(241, -7)} C{joint(169, -4)} {joint(73, -8)} {joint(33, -4)} C250-7 224-16 198-13 Q156-17 119-11 Q36 10-42-4 Q-115-15-128-82Z"
    side = top + under
    shape(
        side,
        lg(98, -218, 98 - 1.69 * curl, 9, "ffd19c", "eb9666", "a45348", "66384a", "3b354a"),
        "462532",
        4.0,
    )
    with clip(side):
        fill(
            f"M-150-122Q-106-42-9-61L155-99Q227-109 249-74Q{joint(90, -31)} {joint(232, -75)}L{joint(476, -26)}V46H-162Z",
            lg(28, -114, 14, 15, "b74b3f00", "c95f42a1", "50304490"),
            0.94,
        )
        with group(233, -108, 1, curl, pivot=(0, -107)):
            stroke("M29-207Q173-190 250-203", "ffcf92", 14, 0.6)
            stroke("M267-205Q223-181 234-160M282-205Q240-184 250-154", "8e3d3b", 3, 0.45)
            fill("M243-63Q248-17 288 17L434 51H227Z", "75343c", 0.30)
            stroke("M241-66Q244-36 262-20M258-52Q260-35 273-23", "6c333b", 3, 0.8)
            stroke("M44-11Q135-7 237-13", "bf7963", 4, 0.5)
        oval(5, -69, 122, 79, radial(-27, -72, 112, "ff9c65", "e9735500"), 0.57)
        stroke("M-119-59Q-71 17 39-9Q96-20 137-19", "6dc4b7", 13, 0.22 + 0.46 * lit, 4)
        stroke("M-125-77Q-106-11-40-6Q3 2 77-10", "91d3bd", 4.6, 0.43 + 0.41 * lit)
        stroke("M-64-169Q49-213 184-206", "ffd097", 6, 0.65)
        stroke("M223-209Q206-195 212-165M237-212Q221-197 225-176", "9e4f49", 2.6, 0.5)
        fill("M173-96Q191-46 238-28L231 2L219-3Q178-46 173-96Z", "612d39", 0.4)
        stroke("M201-58Q215-31 238-14M197-40Q205-23 214-19", "592f36", 4, 0.68)
        for j in range(8):
            dx = 10 * j
            stroke(f"M{-76 + dx}-40 q19 17 13 44", "813c39", 1.4, 0.23)
        glow(-43, -16, 123, "7ed9c1", 0.15 * lit, 40)
    nail = "M-133-111Q-134-131-105-156Q-45-213 47-212Q81-210 88-186Q97-158 69-138Q26-111-45-99Q-133-82-133-111Z"
    shape(nail, lg(-61, -192, 19, -105, "ffd7ae", "eea283", "cc6f62", "933e46"), "873d42", 3.5)
    with clip(nail):
        fill("M-160-70L-56-76Q-99-126-32-198L-104-186Z", "ffd8b2", 0.82)
        fill("M45-213Q64-195 64-157Q65-125 28-115L107-138L92-220Z", "ffbd96", 0.69)
        stroke("M-100-145Q-45-185 36-194", "fff1c4", 9, 0.61)
        stroke("M-69-149Q-35-166 12-172", "ffe0c0", 4, 0.51)
        stroke("M-114-96Q29-100 75-142", "bdd0ad", 4, 0.43)
    stroke("M-128-130Q-74-211 49-214", "ffd19f", 5, 0.93)
    stroke("M74-132 Q102-161 89-190", "823d45", 3, 0.72)
    glow(-50, -171, 121, "ffbc73", 0.21, 48)


def fingertip(x, y, s, angle, bend, lit=1):
    with group(x, y, s, angle):
        pad(bend, lit)


def almost(t):
    u = ramp(t, 76.35, 77.86)
    # The pad stops in the air. A slight retreat starts on the child's intake of breath.
    down = smooth(t, 76.32, 77.08)
    backoff = smooth(t, 77.45, 77.99)
    tremble = bell(t, 77.21, 0.22)
    x = 858 - 114 * down + 66 * backoff + 1.4 * sin(t * 47) * tremble
    y = 227 + 204 * down - 119 * backoff + 1.7 * sin(t * 49) * tremble
    setpiece(back, offset=-9 * u)
    with camera(773 + 33 * u, 398 - 12 * u, 1.035 + 0.092 * u, -3.1 + 1.07 * u):
        with layer(blur=11):
            fingertip(x + 320, y - 22, 0.90, -14, -9, 0.49)
        setpiece(keys)
        glow(691, 481, 356, "7ddfd0", 0.27, 83)
        # Shadow compresses onto the key even though the fingertip doesn't make contact.
        oval(
            x - 29,
            522,
            220 - 63 * down,
            27,
            "091724",
            0.095 + 0.31 * down - 0.19 * backoff,
            27 - 9 * down,
        )
        fingertip(x, y, 1.138, -24 + 8 * down - 7 * backoff, -7 - 11 * down + 6 * backoff, down)
        glow(561, 401, 151, "63cece", 0.05 * down)
    rect(0, 0, 1600, 800, lg(0, 0, 1600, 0, "0312266e", "06132900", "04172b00", "06132563"))
    glow(1209, 0, 451, "f99255", 0.29)


def pressed(t):
    # The same instrument and the same framing as the near miss, with actual key travel.
    in_air = 1 - smooth(t, 1.63, 2.04)
    pull = smooth(t, 2.14, 2.50)
    key_drop = 29 * (smooth(t, 2.01, 2.10) - smooth(t, 2.14, 2.24))
    x = 749 + 121 * in_air + 54 * pull
    y = 492 + key_drop - 232 * in_air - 191 * pull
    setpiece(back)
    kick = bell(t, 2.094, 0.055)
    with camera(730 + 16 * pull, 421 + 5 * kick, 1.164 + 0.035 * kick, -2.2):
        with layer(blur=10):
            fingertip(x + 361, y - 65, 0.90, -14, -9, 0.51)
        keys(key_drop)
        oval(x, 527 + key_drop, 182, 25, "061222", 0.57 - 0.35 * in_air, 18)
        glow(742, 503, 378, "6affbf", 0.22 + 0.26 * kick, 118)
        fingertip(x, y, 1.136, -17 - 12 * in_air + 2 * kick, -17 + 6 * in_air - 2 * kick, 1)
    glow(1292, 120, 452, "ffab62", 0.39)
