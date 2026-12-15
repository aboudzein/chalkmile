"""Nadia's performance. The receiver, hand and elbow have separate constraints.

The handset's origin is the centre of its earpiece. Its positive y-axis runs
toward the microphone. All anatomy outside the hand is in the actor's space.
"""

from dataclasses import dataclass
from math import atan2, cos, degrees, hypot, radians, sin, sqrt

from ink import (
    anim,
    bell,
    bound,
    clip,
    fill,
    glow,
    group,
    lg,
    line,
    mix,
    north,
    outline,
    oval,
    pulse,
    radial,
    rect,
    ring,
    shape,
    smooth,
    stroke,
)

INK = "121727"
CREASE = "71353b"
SHADE = "472436"


def rotate(x, y, angle):
    a = radians(angle)
    return x * cos(a) - y * sin(a), x * sin(a) + y * cos(a)


def bezier(a, b, c, d, u):
    h = 1 - u
    return h**3 * a + 3 * h * h * u * b + 3 * h * u * u * c + u**3 * d


def elbow_point(shoulder, wrist, reach):
    """Two rigid bones. Bend down and out toward us, out of the child's space."""
    sx, sy = shoulder
    wx, wy = wrist
    # z increases toward the audience. The hand is closer while reading the caller ID.
    dx, dy, dz = wx - sx, wy - sy, 172 + reach * 119
    d = sqrt(dx * dx + dy * dy + dz * dz)
    ux, uy, uz = dx / d, dy / d, dz / d
    upper, lower = 442, 455
    along = (upper**2 - lower**2 + d**2) / (2 * d)
    radius = sqrt(max(0, upper**2 - along**2))
    ax, ay, az = -0.34, 1, 0.27
    proj = ax * ux + ay * uy + az * uz
    px, py, pz = ax - ux * proj, ay - uy * proj, az - uz * proj
    n = sqrt(px**2 + py**2 + pz**2)
    return sx + ux * along + radius * px / n, sy + uy * along + radius * py / n


@dataclass(frozen=True)
class Call:
    time: float
    ear: tuple[float, float]
    receiver: tuple[float, float]
    angle: float
    grip: float
    contact: float
    shoulder: tuple[float, float]
    wrist: tuple[float, float]
    elbow: tuple[float, float]
    light: float
    glow: float

    def frame(self):
        return group(*self.receiver, angle=self.angle)

    def on_case(self, x, y):
        dx, dy = rotate(x, y, self.angle)
        return self.receiver[0] + dx, self.receiver[1] + dy


def call_pose(t, ear, tilt, turn, shoulder, light):
    # Hold still long enough to read the screen. The wrist turns before the forearm
    # rises. The last few centimetres are horizontal, with a tiny settling motion.
    read = smooth(t, 8.93, 9.68)
    lift = smooth(t, 9.85, 10.79)
    contact = smooth(t, 10.56, 10.78)
    touch = bell(t, 10.77, 0.145)
    settle = bell(t, 11.02, 0.24)
    ring = pulse(t, 8.63, 8.72, 9.30, 9.41) + pulse(t, 9.71, 9.8, 10.31, 10.48)
    glow_in = pulse(t, 8.64, 8.81, 10.23, 10.52) * (0.72 + 0.21 * ring)
    squeeze = anim(
        t,
        (8.7, 0.17),
        (9.48, 0.14),
        (9.82, 0.73),
        (10.41, 0.48),
        (10.83, 0.91),
        (11.29, 0.47),
        (15.36, 0.32),
        (16.92, 0.79),
        (17.82, 0.83),
        (19.62, 0.18),
        (30.7, 0.24),
        (31.95, 0.44),
        (33.54, 0.29),
        (34.81, 0.7),
        (35.76, 0.92),
        (37.74, 0.48),
        (49.88, 0.31),
        (50.62, 0.72),
        (51.8, 0.38),
        (55.1, 0.24),
        (57.3, 0.85),
        (58.63, 0.96),
        (60.8, 0.33),
        (63.54, 0.54),
        (65.34, 0.78),
        (67.69, 0.35),
        (69.68, 0.23),
        (70.47, 0.53),
        (71.71, 0.89),
        (72.7, 0.41),
        (77.84, 0.17),
    )
    # Microphone sweeps toward the mouth when speaking, then swings back a
    # little as she listens. Only the earpiece stays against her head.
    listen = anim(
        t,
        (10.75, -1),
        (11.31, 2),
        (15.03, 2),
        (16.57, -2.6),
        (17.9, -2),
        (18.87, 3.9),
        (31, 1.6),
        (32.02, -2.6),
        (33.05, -2),
        (34.62, 1.6),
        (35.54, -4.1),
        (37.86, -0.6),
        (50, 2),
        (50.85, -2.1),
        (52, 2.8),
        (55.25, 3),
        (57.42, -3.1),
        (58.93, -2.4),
        (63, 0.6),
        (64.87, -3.5),
        (68.26, 1.8),
        (70.13, 1.5),
        (71.5, -1.7),
        (73.85, 3.3),
    )
    angle = -27.4 + tilt * 0.64 + listen + 2.3 * turn + 1.1 * sin(t * 1.67) - 1.5 * touch
    angle = mix(16 - 7 * read, angle, smooth(t, 9.79, 10.63)) + 0.58 * sin(t * 93) * ring
    ex, ey = ear
    x = bezier(168 + 8 * read, 59, -10, ex - 7 + 3 * touch - 3 * settle, lift) + 1.2 * ring * sin(
        103 * t
    )
    y = bezier(703 - 207 * read, 435, ey + 3, ey - 2 + 1.6 * settle, lift) + 1.4 * ring * cos(117 * t)
    dx, dy = rotate(-124 + 3 * squeeze, 268 - 4 * squeeze, angle)
    wrist = x + dx, y + dy
    elbow = elbow_point(shoulder, wrist, 1 - lift)
    return Call(t, ear, (x, y), angle, squeeze, contact, shoulder, wrist, elbow, light, glow_in)


def sleeve(pose):
    """Coat drawn in segments with the elbow seam hidden by the near forearm."""
    sx, sy = pose.shoulder
    ex, ey = pose.elbow
    wx, wy = pose.wrist
    a = degrees(atan2(-(ex - sx), ey - sy))
    d = hypot(ex - sx, ey - sy)
    with group(sx, sy, angle=a):
        shape(
            f"M-104 29 Q-103 -94 -27 -98 Q50 -110 89 -6 C114 86 84 {d - 109} 91 {d - 25} Q95 {d + 77} 0 {d + 92} Q-97 {d + 85} -95 {d - 16} L-108 100Z",
            lg(-115, 16, 102, 84, "467380", "264e60", "122a40", "0c1d31"),
            INK,
            4,
        )
        fill(
            f"M-98 33Q-106 -51 -30 -91 Q-67 -41 -50 57 L-57 {d * 0.66} L-96 {d - 40}Z",
            lg(-104, -40, -45, d * 0.65, "72a3a2", "417585", "29516a"),
            0.62,
        )
        stroke("M-100 36Q-92-70-32-75Q40-84 70-18", "0e2133", 7, 0.84)
        stroke("M-91 17Q-85-52-35-64", "9cc0b1", 4, 0.6)
        stroke(f"M-73 92Q-61 {d * 0.46} -81 {d - 68}", "0d2539", 4, 0.72)
        fill(f"M-86 {d - 132}L5 {d - 72}L-41 {d - 81}L-2 {d - 43}L-97 {d - 76}Z", "122940", 0.69)
    b = degrees(atan2(-(ex - wx), ey - wy))
    length = hypot(ex - wx, ey - wy)
    with group(wx, wy, angle=b):
        # The near forearm catches the street light and folds where it bends.
        shape(
            f"M-70 26Q-82 51-85 122L-97 {length - 50} Q-113 {length + 77}-5 {length + 87} Q85 {length + 92} 103 {length - 10} Q105 {length - 65} 94 {length - 112} L78 37Z",
            lg(-99, 158, 89, 111, "3c6c79", "285265", "163344", "0b2132"),
            INK,
            4,
        )
        fill(
            f"M-63 77Q-63 146-38 163L-61 155L-39 190L-74 {length - 52}L-93 {length - 18}L-82 143Z",
            lg(-60, 66, -95, length, "699a9c", "3c6783", "1c3751"),
            0.61,
        )
        stroke(f"M68 63L79 {length - 105}L98 {length - 61}", "071a2c", 6, 0.79)
        stroke(f"M73 78L84 {length - 106}", "ffaf67", 3, 0.36 + pose.light * 0.35)
        fill(
            f"M-79 {length - 96}Q-11 {length - 115} 49 {length - 144}L13 {length - 111}L63 {length - 111}Q6 {length - 79} -79 {length - 96}Z",
            "102739",
            0.69,
        )
        stroke(f"M-55 {length - 73}Q-8 {length - 79} 33 {length - 85}", "71909a", 3, 0.47)
        # Base of wrist overlaps both the hand and the knitted cuff.
        shape(
            "M-46-80L54-79Q43-24 53 30L53 69H-56L-52 7Z",
            lg(-53, 0, 54, 5, "82434a", "b86955", "753744"),
            SHADE,
            2.6,
        )


def cuff(pose):
    wx, wy = pose.wrist
    ex, ey = pose.elbow
    b = degrees(atan2(-(ex - wx), ey - wy))
    with group(wx, wy, angle=b):
        shape(
            "M-67 3Q-10 -21 70 1L75 54Q11 38-79 70Z",
            lg(-72, 12, 70, 7, "477986", "203f52", "0e2235"),
            INK,
            3,
        )
        for x in range(-58, 64, 11):
            off = (x / 68) ** 2 * 10
            line(x, off + 1, x - 2, off + 37, "619198", 2.5, 0.42)
        stroke("M-66 6Q-1 -14 65 4", "93bbb0", 3, 0.74)
        shape(
            "M-81 41Q-30 18 83 37L90 106Q-17 90-87 117Z",
            lg(-87, 44, 85, 87, "447580", "274d60", "102637"),
            INK,
            3,
        )
        stroke("M-79 46Q-23 27 70 39", "7eafaa", 3, 0.74)
        stroke("M-81 101Q-34 83 83 94", "4c6d79", 2, 0.83)
        stroke("M-81 106Q-34 88 83 99", "0b2039", 3)
        oval(49, 67, 13, 14, "101a27")
        oval(48, 65, 11, 11, lg(44, 55, 53, 75, "d59461", "704534", "30222f"))
        stroke("M40 63Q41 54 51 56", "ffe6a2", 2, 0.73)


def handset(pose):
    # The spine has thickness. The glass lies on the cheek side of the case.
    with pose.frame():
        shade = pose.contact
        rect(-49, -23, 116, 271, "281122", 0.37 * shade, 20, 8)
        rect(-49, -28, 111, 272, lg(50, -20, 61, 198, "d98f54", "765047", "19182a"), r=17)
        rect(-53, -28, 110, 272, "091420", r=18)
        rect(-55, -31, 107, 272, lg(-42, -26, 55, 94, "96b6b8", "315469", "142535"), r=17)
        rect(-51, -26, 99, 260, lg(39, -40, -34, 212, "29495c", "122b3a", "102132", "15202f"), r=14)
        stroke("M-39-29L34-29Q49-29 51-14", "ffcb84", 2.2, 0.62 + pose.light * 0.34)
        line(57, -3, 57, 130, "ffa057", 1.9, 0.24 + pose.light * 0.49)
        line(53, 0, 61, 0, "211827", 2.4)
        rect(54, 55, 6, 36, "050e1a", r=2.6)
        line(59, 60, 59, 88, "ba8966", 1.5, 0.8)
        # Lens reflections shift independently of the back.
        rect(-48, -20, 45, 68, "081622", r=13)
        outline(-48, -20, 45, 68, "538296", 1.4, 0.69, r=13)
        for cy in (-4, 27):
            x = -30
            oval(x + 1, cy + 3, 14, 14, "010914")
            oval(x, cy, 14, 14, lg(-39, cy - 12, -19, cy + 11, "a4bab0", "406272", "0c2738", "7f9395"))
            oval(x, cy, 11.9, 11.9, radial(x + 2, cy + 3, 11, "315274", "07172b", "020712"))
            ring(x, cy, 7.6, 7.6, "21466b", 0.93)
            oval(x + pose.angle * 0.104, cy - 5, 3.4, 2.1, "ccfbff", 0.83)
            oval(x + 5, cy + 3, 1.8, 1.4, "63bfee", 0.75)
        oval(-10, 10, 4.2, 4.2, "ffd894")
        oval(-11, 10, 2.8, 2.8, "fff2d9")
        north(2, 102, 12, "345064")
        if pose.glow:
            glow(63, 97, 117, "73dbfa", 0.56 * pose.glow, 167)


def fingertip(x, y, length, angle, width, bend, curl, light):
    """Draw a finger from its first knuckle. Bend the tip around the case's rim."""
    with group(x, y, angle=angle), group(0, 0, length / 120, sy=width / 34):
        # The middle joint lifts, the pad lands on the case and the short
        # distal segment bends around the edge. Compression shortens the nail.
        b = bend
        p = f"M-18 6 Q-18 -14 -1 -20 Q14 -25 38 -23 Q46 -25 54 -21 L82 {-16 + b * 0.18} Q88 {-16 + b * 0.23} 94 {-12 + 0.46 * b} C111 {-9 + 0.60 * b} 124 {b - 6} 117 {b + 6} Q113 {b + 17} 99 {b + 14} L81 {12 + 0.49 * b} Q75 {12 + 0.3 * b} 68 {12 + 0.27 * b} L43 12 Q20 16 1 19 Q-17 19-18 6Z"
        with group(2, 5):
            fill(p, "1b1525", 0.57, 3)
        shape(p, lg(29, -21, 17, 16, "eeac78", "d07859", "b65d4c", "783445"), "562738", 2.4)
        with clip(p):
            fill(f"M-6-15Q26-26 50-18L78 {-12 + 0.28 * b} Q60-3 48-5L6 2L-4 9Z", "ffe2a3", 0.11)
            fill(
                f"M55 -19Q70 -11 76 8 L58 14 L79 {16 + 0.51 * b} L128 {b + 22} L126 {b - 22}Z",
                lg(68, -19, 97, b + 16, "c06b45", "ffb77e", "a45748"),
                0.51,
            )
            if curl:
                oval(118, b - 4, 17, 26, "552535", curl * 0.67, 6)
            stroke(
                f"M0-17Q18 -23 35 -21L46-21M58 -18L79 {-13 + 0.15 * b}",
                "ffda9e",
                2.9,
                0.71 + light * 0.23,
            )
            stroke("M40 -17Q45-14 43-7M47-16L48-12", "884040", 1.7, 0.7)
            stroke(f"M81 {-10 + 0.19 * b}q3 4 0 9", "753642", 1.6, 0.62)
            with group(93, 0.63 * b - 4, 1 - curl * 0.32, angle=b * 1.23, sy=1 - curl * 0.25):
                fill(
                    "M-2-5 Q4-11 17-5 Q23-3 21 4 L17 9 Q7 11-3 7Q-6-1-2-5Z",
                    lg(6, -6, 7, 10, "ffd1a6", "e79777", "c77564"),
                    0.78,
                )
                stroke("M0 -4Q6 -7 15 -4", "ffe2bb", 1.8, 0.83)
                stroke("M17-3Q23 1 17 8", "f8ba96", 1.6, 0.85)


def grip(pose):
    t = pose.time
    pressure = pose.grip
    # Thumb wraps behind the spine, on the lit screen side.
    with pose.frame(), group(0, -10 * bell(t, 9.84, 0.17)):
        shape(
            "M-89 146Q-85 89-70 69Q-62 53-47 62L-28 121L-47 171Z",
            lg(-74, 137, -51, 62, "6f3440", "c77654", "ffac6c"),
            CREASE,
            2,
        )
    handset(pose)
    with pose.frame(), group(0, -3 * pressure):
        reach = 1 - pose.contact
        # She shifts her index finger once when listening for the answer,
        # again as her voice catches. The other fingers keep their purchase.
        loose = (
            pulse(t, 17.74, 18.14, 18.28, 18.78)
            + pulse(t, 50.04, 50.48, 50.61, 51.1)
            + pulse(t, 70.16, 70.44, 70.53, 71.04)
        )
        little = bell(t, 18.42, 0.28) + bell(t, 50.98, 0.31) + bell(t, 71.19, 0.38)
        palm = "M-175 277 Q-164 237-153 188Q-141 140 -117 112Q-97 91-73 115L-38 139L-13 169Q14 202-14 230C-32 250-61 264-67 288L-96 320Z"
        fill(palm, lg(-152, 246, -27, 123, "7c3843", "b95d4a", "de8359"))
        stroke(
            "M-174 266Q-164 237-153 188Q-141 140-117 112M1 203Q-2 218-14 230C-32 250-61 264-67 288",
            "462332",
            3.4,
        )
        fill("M-172 272Q-143 179-118 144Q-153 220-125 258L-100 268L-68 240L-69 281Z", "713045", 0.39)
        # A curved fan, with the middle and ring fingertips just over the rim.
        fingertip(
            -108,
            127,
            117 + 3 * pressure,
            -33 + 4 * pressure - reach * 3 - loose * 9,
            34,
            3 + 6 * pressure - loose * 4,
            0,
            pose.light,
        )
        fingertip(
            -78, 150, 144 + 2 * pressure, -25 + pressure * 2, 36, 6 + 5 * pressure, 0.77, pose.light
        )
        fingertip(
            -55, 179, 119 + 1 * pressure, -23 + pressure * 2, 34, 6 + 6 * pressure, 0.87, pose.light
        )
        fingertip(
            -33,
            207,
            82 + 5 * pressure,
            -12 - 4 * pressure + 6 * little,
            28,
            3 + 4 * pressure,
            0.13,
            pose.light,
        )
        # Smooth metacarpals into the fingers well before the knuckle crease.
        skin = "M-175 271L-151 184Q-141 145-124 126Q-111 112-93 113Q-82 122-86 141Q-83 135-70 134Q-57 135-55 145L-57 165Q-43 155-36 168L-35 190Q-17 184-17 208Q-31 230-50 246L-85 270Z"
        fill(skin, lg(-117, 236, -75, 126, "984748", "c56a50", "da7851"))
        fill("M-133 166Q-118 118-102 115Q-89 107-88 125L-104 152L-134 217Z", "ffb574", 0.4)
        fill("M-119 220L-83 147Q-64 129 -59 149L-74 174Z", "efa169", 0.32)
        stroke("M-155 192 Q-142 137-122 115", "f2a573", 2.8, 0.72)
        stroke(
            "M-88 147Q-79 133-60 130M-65 176Q-53 159-33 156M-44 203Q-35 194-22 190", "83383a", 2.4, 0.8
        )
        stroke("M-111 216Q-93 188-78 177M-91 229Q-73 205-56 194M-66 231L-41 208", "ffb878", 2, 0.33)
        stroke("M-141 235Q-126 216-118 186M-55 243Q-36 231-22 207", "81393d", 2.2, 0.54)
    cuff(pose)


def phone_arm(pose):
    sleeve(pose)
    grip(pose)


def hold(t):
    """The forearm gathers the blanket before her thumb moves."""
    hug = anim(
        t,
        (5.9, 0),
        (7.24, 0.06),
        (8.56, 0.52),
        (11.3, 0.24),
        (16.95, 0.25),
        (19.71, 0.58),
        (31.1, 0.35),
        (35, 0.24),
        (36.9, 0.64),
        (49.76, 0.33),
        (51.86, 0.1),
        (55.3, 0.45),
        (58.8, 0.71),
        (64, 0.41),
        (67.3, 0.33),
        (68.44, 1),
        (69.6, 0.90),
        (71.29, 0.72),
        (74, 0.93),
    )
    tuck = pulse(t, 67.28, 68.33, 68.74, 69.94)
    return hug, tuck


def far_sleeve(hug, tuck):
    # In Noor's coordinates. Paint this behind the quilt, and the hand in front.
    with group(0, -65 * tuck):
        shape(
            "M154 78Q235 48 301 64 C371 86 399 178 411 231 L422 314 Q419 425 340 462 L94 457Z",
            lg(397, 206, 301, 273, "6c6b64", "3a515c", "102338"),
            INK,
            4,
        )
        stroke("M310 74Q368 92 391 188", "f6a86c", 5, 0.6)
        stroke("M418 308Q383 372 326 369", "0a1c30", 7)
        stroke("M391 342Q374 361 342 362", "55878f", 4)


def cradling_hand(t, hug, tuck):
    # The thumb alone touches the top fold. The palm supports the weight.
    squeeze = bell(t, 68.64, 0.42) + 0.28 * bell(t, 8.28, 0.44)
    with group(339 - 10 * hug, 256 - 76 * tuck - 18 * hug, angle=6 + 8 * tuck):
        # Cast shadow on the blanket. Fingertips land one at a time.
        oval(-58, 25, 116, 70, "32172d", 0.57, 16)
        stroke("M-6 -38 Q-41-61-77-60", "2e152e", 30, 0.48, 9)
        shape(
            "M40-13Q65 36 53 86Q1 129-91 97Q-124 79-144 46L-109-29Z",
            lg(-113, -19, -113, 85, "e9946b", "c76d57", "71303e"),
            "522838",
            3,
        )
        for i, (y, x, length, angle, width) in enumerate(
            [
                (69, -37, 95, -4, 29),
                (48, -54, 114, -2, 33),
                (23, -48, 137, 3, 36),
                (-3, -37, 136, 8, 37),
            ]
        ):
            bend = angle - 2 * hug + 3 * squeeze + i * 0.68 * tuck
            with group(x, y, -1, bend, sy=1):
                fingertip(0, 0, length, width * 0.08, width, 3 + 2 * hug, 0.28, 1)
        # Wrist comes in from behind and wraps the far side of the child.
        fill(
            "M45 -17Q29 -56-14-54Q-61-57-104-23L-98-7Q-82-7-92 19Q-82 37-90 51Q-79 57-82 73Q-51 102-8 100Q59 90 61 59Z",
            lg(-25, -50, -82, 83, "e59365", "d17b55", "a55649", "763642"),
        )
        stroke("M-96 2L-43 7M-100 34Q-71 34-49 41M-87 65L-59 71", "863b3c", 3, 0.75)
        stroke("M-61-9Q-16-10 7 3M-39 15L-8 27", "f8a06f", 3, 0.53)
        # Small wrist rotation carries the thumb along the seam, never across her eye.
        with group(-15, -34, angle=6 + 18 * tuck + 6 * squeeze):
            stroke("M-3 -5 Q-41-13 -85-39L-116-39", "281931", 33, 0.36, 9)
            shape(
                "M28 30 Q28-10-10-24 L-60-45 Q-66-50-79-48 L-113-51 Q-138-51-131-31 Q-126-18-99-14L-78-9 Q-62 8-24 21",
                lg(-20, -45, -47, 9, "ffc182", "d67551", "ac5648"),
                "572539",
                2.5,
            )
            fill("M-57-35Q-79-44-108-45Q-132-49-128-34Q-105-36-90-32L-60-23Z", "ffa469", 0.82)
            stroke("M-127-43 Q-118-50-94-47 L-71-45M-62-42L-25-28", "ffe29f", 3, 0.92)
            fill("M-126-41Q-116-48-104-41L-102-32Q-113-29-125-34Z", "ffca9b", 0.85)
            stroke("M-122-43L-114-44M-74-36Q-70-36-69-29", "8d423f", 1.7, 0.75)
            stroke("M-53 -11 Q-22 11 -17 17", "863742", 2.6, 0.55)
        # A far sleeve cuff around her wrist.
        with group(44, 26, angle=-6 - 4 * hug):
            shape(
                "M-16-74Q19-42-2 58L51 48Q79-24 14-82Z",
                lg(-11, -50, 13, 60, "497783", "1d4659", "102639"),
                INK,
                3,
            )
            stroke("M-6-69Q26-38 6 54M10-72Q38-44 21 26", "7fa7a6", 3, 0.61)
            stroke("M-5-78L15-82Q39-57 46-37", "ffbc7a", 3, 0.79)


def expression(t):
    """Play against the line. A short attempt to reassure Sami, then a flicker of hope."""
    comfort = pulse(t, 6.09, 6.59, 7.49, 8.28)
    hope = pulse(t, 50.1, 50.81, 51.31, 52.56) + 0.62 * pulse(t, 56.12, 56.88, 57.49, 58.43)
    wince = pulse(t, 31.18, 31.99, 32.41, 33.34) + 0.87 * pulse(t, 34.26, 35.63, 36.5, 37.54)
    read = pulse(t, 8.87, 9.34, 10.07, 10.69)
    ache = (
        0.7 * pulse(t, 18.33, 19.11, 20.33, 23.6)
        + pulse(t, 57.61, 58.51, 59.55, 60.26)
        + pulse(t, 70.38, 71.37, 72.32, 73)
    )
    return comfort, hope, wince, read, ache


def delivery(t, op, roundness):
    """Amplitude provides timing. These accents shape the words we see in close-up."""

    def accents(width, *beats):
        return max(bell(t, beat, width) for beat in beats)

    # Press both lips on "baby", "room", "message", "beds", "buildings", "Maya" and "expecting".
    press = accents(
        0.045, 7.218, 7.438, 16.91, 31.956, 33.906, 36.373, 37.15, 64.48, 65.3, 67.817, 68.88, 71.245
    )
    # "longer", "you", "room", "your", "all", "what", "holding", "for".
    round_vowel = accents(0.12, 6.89, 16, 16.7, 31.76, 32.98, 50.69, 55.82, 56.67, 57.29)
    # The held vowels of "three" and "different" spread sideways.
    spread = accents(
        0.114, 6.52, 7.55, 15.925, 32.17, 33.181, 33.773, 35.81, 36.12, 37.414, 56.17, 57, 70.94, 71.43
    )
    soft = accents(0.17, 7.54, 15.94, 32.39, 33.89, 34.16, 37.32, 51.08, 57.54, 65.97, 71.18, 71.93)
    comfort, hope, wince, _, ache = expression(t)
    # A barely parted mouth for the intake of breath and an uneven release.
    air = accents(0.146, 7.82, 15.543, 31.37, 50.38, 55.58, 58.11, 70.5, 72.03)
    op = bound(max(op * (0.98 - 0.27 * spread), soft * 0.29, 0.16 * air) * (1 - press))
    return (
        op,
        bound(0.19 * roundness + 0.82 * round_vowel - 0.34 * spread),
        spread,
        comfort,
        hope,
        wince,
        ache,
    )


def nadia_mouth(t, op, roundness, concern, turn, drop):
    op, o, spread, comfort, hope, wince, ache = delivery(t, op, roundness)
    a = op**0.79
    release = ache * bell(t, 72.03, 0.44)
    width = 46 + 8 * spread + 2 * hope - 16 * o - 2 * ache
    h = 2.3 + concern * 4.6 - 10 * comfort - 7.8 * hope + 3.5 * ache + wince * 2.8
    left = h - 3 * comfort - 2.3 * hope + 2.4 * wince
    right = h + 1.7 * ache
    upper = -1.5 - 4.5 * a
    lower = upper + 1 + 29 * a
    tension = 1.15 * release * sin(32 * t)
    with group(
        301 + turn * 17 + o * 3, 382 + drop * 0.56 + 1.5 * a + tension, 1.08, -5 - 1.15 * comfort
    ):
        # Cupid's bow, visible inner edge and a soft shadow under the lower lip.
        shadow = lower + 14
        oval(0, shadow + 4, width * 0.53, 4.3, "5d2834", 0.36, 3.2)
        start = f"M{-width} {left}"
        top = f"Q{-width * 0.4} {upper - 10} 4 {upper - 4} Q{width * 0.42} {upper - 10} {width} {right}"
        inner = (
            f"Q{-width * 0.45} {upper - 2} 4 {upper + 1} Q{width * 0.48} {upper - 3} {width} {right}"
        )
        bottom = (
            f"C{width * 0.63} {lower * 1.37 + 11} {-width * 0.44} {lower * 1.3 + 13} {-width} {left}Z"
        )
        inside = f"C{width * 0.67} {lower * 1.29} {-width * 0.56} {lower * 1.37} {-width} {left}Z"
        fill(
            start + top + bottom,
            lg(0, upper - 6, 0, lower + 9, "77303a", "993e40", "cc6151", "a64b48"),
            0.84,
        )
        fill(start + top + f"Q5 {upper + 7} {-width} {left}Z", "722c39", 0.64)
        if a > 0.045:
            with clip(start + inner + inside):
                rect(-62, -18, 129, 65, "3c1928")
                oval(7, lower + 3, 29, 4 + 7 * a, "ac4946", 0.94)
                oval(13, lower + 2, 15, 3.6, "db7357", 0.83)
                oval(
                    1,
                    upper - 1,
                    width * 0.82,
                    4.3 + 3.25 * spread - 3.7 * o,
                    "ffdfb8",
                    bound((a - 0.04) * 5) * 0.9,
                )
        stroke(start + inner, "592130", 2.85)
        if a > 0.08:
            stroke(f"M{width} {right}" + inside[:-1], "692337", 2.3, bound((a - 0.08) * 6))
        stroke(f"M-15 {lower + 5}Q-4 {lower + 8.2} 6 {lower + 5.8}", "ffbd8a", 2.4, 0.81)
        stroke(f"M10 {lower + 5.7}l4 -1", "ffbea1", 1.8, 0.72)
        oval(-width + 1, left, 3.6, 2.45, "74323b", 0.57)
        line(-width - 2, left + 2, -width + 2, left + 3.8, "f7a675", 1.9, 0.69)
