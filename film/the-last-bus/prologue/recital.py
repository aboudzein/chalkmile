"""The audience as seen from a twelve-year-old's seat at a grand piano."""

from math import cos, sin
from random import Random

from ink import (
    anim,
    bell,
    blink,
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
    ramp,
    rect,
    ring,
    setpiece,
    shape,
    smooth,
    stroke,
    text,
)

from .cast import Acting, boy, dad
from .home import chair_back, chair_front, score_paper
from .keepsakes import legs, pass_card, resting_hand, rose, star
from .light import dust, flare, pool
from .music import CONCERT


def paper_crystal(x, y, s, angle=0):
    with group(x, y, s, angle):
        for k in range(6):
            with group(0, 0, 1, 60 * k):
                fill("M-3 0L-4-41L-11-49L0-64L11-49L4-41L3 0Z", "c8e8eb", 0.87)
                stroke("M-23-40L0-23L23-40M-17-42L0-29L17-42", "cee5df", 4)
                fill("M-5-3L-22-19L-6-18Z", "ffecd1")


def curtain(x, y, z=1):
    with group(x, y, z, sy=abs(z)):
        drape = "M-80-11H387Q363 96 279 215Q224 300 160 349Q253 491 259 592Q206 623 184 598Q92 630 62 607L-80 616Z"
        with clip(drape):
            rect(-80, -31, 520, 751, lg(-4, 3, 343, 260, "300e29", "8b1f32", "371029", "b52f2e"))
            for k in range(9):
                w = 2.57 + k * 1.85
                d = f"M{52 * k - 12} -30 Q{36 * k} 162 {14 * k + 34} 349 Q{24 * k + 22} 468 {30 * k + 8} 654"
                stroke(d, "190d1f", w * 2.25, 0.75, 4.2)
                stroke(d, "300924", w, 0.93)
            for k in range(6):
                d = f"M{60 * k + 29} -23 Q{45 * k + 27} 166 {19 * k + 46} 354 Q{31 * k + 39} 483 {38 * k + 29} 617"
                stroke(d, "ef6337", 8, 0.45, 5)
                stroke(d, "fb9550", 3, 0.41)
            rect(-82, -21, 550, 696, lg(-2, 159, 259, 348, "230d18cc", "170c1e13", "ef57291a"))
        stroke("M379 41Q286 228 159 348Q246 492 259 589", "ea8149", 5, 0.63)
        for j in range(5):
            stroke(f"M-44 {384 - 4 * j} Q106 {383 - 3 * j} 171 {358 - 5 * j}", "d99951", 5)
        stroke("M174 343Q196 366 178 419", "e8a051", 6)
        fill("M178 407L161 474L199 469Z", "f5bc5a")


def hall():
    rect(0, 0, 1600, 800, lg(667, -30, 760, 617, "10132b", "153257", "37567a", "684352", "321728"))
    rng = Random(1241)
    for i in range(23):
        x = i * 74
        rect(x, 0, 74, 623, lg(x - 1, 40, x + 73, 40, "1a1234", "4e6280", "545476", "322544"), 0.37)
    # Die-cut paper town and a few little lit windows.
    for j in range(25):
        x = 64 * j - 16
        y = rng.randint(395, 535)
        rect(x, y, 89, 178, "273253")
        fill(f"M{x - 5} {y + 1}L{x + 29} {y - 33}L{x + 86} {y + 3}Z", "728194")
        for i in range(4):
            for k in range(4):
                if rng.random() > 0.6:
                    rect(x + 11 + i * 16, y + 13 + k * 26, 8, 13, "edb870", 0.69)
    for i in range(118):
        oval(
            rng.uniform(0, 1600),
            rng.uniform(31, 453),
            rng.uniform(1, 4),
            rng.uniform(2, 5),
            "f9edc2",
            rng.uniform(0.18, 0.76),
        )
    for x, y, s in [
        (247, 310, 0.63),
        (337, 216, 1),
        (520, 87, 0.63),
        (652, 158, 0.99),
        (859, 54, 1.2),
        (1152, 196, 0.52),
        (1276, 284, 1.02),
        (1011, 97, 0.71),
        (760, 207, 0.51),
        (413, 363, 0.56),
    ]:
        line(x, 0, x, y, "d7e9ec", 1.2, 0.51)
        paper_crystal(x, y, s, x % 31)
    for i in range(58):
        x = i * 28
        y = 77 + 56 * sin(x / 273)
        line(x, y, x + 28, 77 + 56 * sin((x + 28) / 273), "24203b", 2.6)
        oval(x, y + 4, 4, 6, "ffeabc")
        glow(x, y + 6, 19, "ffad61", 0.55)
    # Rows of scuffed oak boards.
    rect(0, 574, 1600, 200, lg(0, 574, 0, 743, "3c2339", "875041", "352039", "130e20"))
    for i in range(42):
        line(i * 42, 574, i * 119 - 1340, 708, "170f1c", 2.81, 0.74)
    for i in range(7):
        line(0, 576 + 18 * i, 1600, 576 + 18 * i, "ffe2a5", 1.6, 0.14)
    oval(744, 592, 636, 61, "fac575", 0.47, 14)
    oval(744, 599, 517, 43, "fff2ba", 0.51, 7)
    rect(0, 666, 1600, 134, lg(0, 665, 3, 793, "160f1e", "521e31", "100d1b"))
    line(0, 661, 1600, 661, "ffb460", 7)
    curtain(-19, -6, 1.01)
    curtain(1614, -6, -1)
    for x in (123, 222, 332, 1330, 1430):
        rect(x - 41, 623, 82, 31, "171321", r=6)
        oval(x, 623, 31, 5, "ffb848")
        glow(x, 616, 102, "ff9c4c", 0.49)
    for x, dx, w in [(396, 401, 870), (1210, 227, 1066)]:
        fill(
            f"M{x - 48}-15H{x + 32}L{w + 231} 650H{dx}Z",
            lg(x, 0, 617, 650, "ffeabd1a", "ffc87c40", "ffc67b05"),
        )
        flare(x, 0, 400, 0.29)


def grand():
    # Keyboard and case in side elevation. The lid brings an amber reflection
    # down toward Evan, but never cuts across his eyes.
    for x, y, k in [(1179, 442, -1), (753, 447, 1), (898, 430, 1)]:
        with group(x, y, k, sy=1):
            shape(
                "M-36-15H23L14 16L9 144H-10L-19 21Z",
                lg(-15, 4, 19, 9, "332338", "0a1020", "1d1c31"),
                "080e18",
                3,
            )
            line(-22, 26, -10, 112, "a36a54", 2)
            rect(-14, 125, 27, 18, "c58144", r=3)
            oval(0, 149, 13, 11, "141328")
            oval(2, 149, 8, 8, "8b6248")
    stroke("M789 452L793 552H843L847 459", "181525", 13)
    line(795, 466, 801, 548, "8f5c3d", 3)
    line(767, 563, 825, 558, "ac6643", 8)
    line(772, 560, 811, 557, "ffd97b", 3)
    shape(
        "M696 353L758 313H1182Q1248 310 1264 357L1271 402Q1251 458 1134 457H686Z",
        lg(771, 316, 774, 471, "6e4350", "0d1222", "232139", "080f1f", "171222"),
        "101020",
        5,
    )
    fill("M795 333H1090L837 451H764Z", lg(896, 325, 866, 441, "ae7d63", "161b2c"), 0.48)
    line(709, 329, 1227, 329, "d9a171", 3)
    line(714, 446, 1199, 446, "bb754a", 2)
    shape(
        "M741 305L1259 161L1260 176L752 323Z",
        lg(914, 218, 1039, 270, "110f1f", "32213b", "101426"),
        "090e1c",
        4,
    )
    stroke("M741 303L1257 159", "ffc478", 5, 0.93)
    line(1012, 241, 1070, 321, "221428", 10)
    line(1014, 240, 1072, 320, "eca354", 3)
    shape("M561 400L680 401L712 351L764 331L759 459L561 460Z", "0a1424", "080f22", 4)
    rect(550, 391, 126, 16, "edd9a6", r=2)
    for i in range(12):
        line(556 + i * 10, 394, 561 + i * 10, 395, "292238", 4)
    with group(688, 352, 0.326, 8):
        score_paper(0)
    shape(
        "M544 406H651Q673 408 705 378L722 379L743 459H546Z",
        lg(552, 419, 749, 471, "182238", "060e1a", "141426"),
        "131223",
        5,
    )
    line(545, 410, 652, 410, "e4a969", 3)


def stage_kid(t):
    spring = t >= 74
    searching = anim(
        t,
        (32.82, 0.04),
        (35.66, 0.08),
        (36.23, 0.82),
        (37.1, 1),
        (39.59, 1),
        (39.99, 0.36),
        (40.21, 0.13),
        (40.56, 0.41),
        (41.21, 0.16),
        (77.74, 0.18),
        (78.53, 1),
        (79.7, 1),
    )
    if spring:
        return Acting(
            0.04 + 0.63 * searching,
            0.85 - 0.99 * searching,
            blink(t, 78.26, 79.33),
            9 - 16 * searching,
            0.23,
            0.17 + 0.78 * smooth(t, 78.16, 78.86),
            0.24,
            5 * cos(t * 5),
            0.22,
            22 + 5 * sin(t * 3),
        )
    beat = sum(bell(t, start + 0.085, 0.139) * strength for start, key, off, strength in CONCERT)
    dx = anim(
        t,
        (33, 0.58),
        (35.91, 0.35),
        (36.09, 0.95),
        (36.54, 0.72),
        (36.81, 0.51),
        (39.52, 0.78),
        (39.68, 0.68),
        (39.84, -0.23),
        (40.56, 0.12),
    )
    return Acting(
        dx,
        0.84 - 0.94 * searching,
        blink(t, 33.82, 35.91, 39.88, 40.23),
        10 + 2 * beat - 16 * searching + 2.2 * sin(3.14 * t),
        0.09 + 0.29 * searching,
        0.31 - 0.26 * smooth(t, 35.83, 36.44) - 0.35 * smooth(t, 36.45, 39.73),
        0.11 + 0.75 * smooth(t, 36.3, 39.79) + 0.42 * bell(t, 39.83, 0.26),
        5 * beat + 4 * sin(t * 5.2),
        0.26 * smooth(t, 36.84, 39.5),
        34 + 15 * sin(t * 4),
    )


def at_piano(t):
    beat = sum(bell(t, start, 0.077) * strength for start, key, off, strength in CONCERT)
    oval(572, 606, 226, 13, "2b151d", 0.61, 6)
    for x in [389, 515]:
        line(x, 472, x - 4, 600, "121222", 17)
        line(x - 7, 480, x - 9, 582, "dd985d", 3)
        oval(x - 4, 596, 11, 5, "da984c")
    rect(359, 457, 185, 35, lg(400, 457, 400, 492, "72404a", "161422", "0d0d1d"), r=8)
    line(365, 467, 538, 467, "d98a5a", 2.8)
    with group(390, 202, 0.296):
        with clip((-252, -165, 936, 1054)):
            boy(t, stage_kid(t), dress=True)
        # One shoe follows the pedal. Keep the near shoe planted.
        shape(
            "M173 744L620 792Q699 809 751 1023L871 1208L763 1266L621 1079L488 948H212Z",
            "13172b",
            "0c1322",
            6,
        )
        with group(734, 1214, 1, 1.9 * sin(7.8 * t) + 3 * beat):
            shape("M-6-17L107-42Q155-33 207-26Q247-27 239 28H-11Z", "141526", "090d1b", 7)
            stroke("M119-37Q170-26 205-24", "b97b59", 6)
        shape(
            "M42 744Q53 819 161 805L532 778Q673 771 646 920L615 1286L467 1289L465 971L118 968Q-2 953 42 744Z",
            lg(47, 793, 169, 1085, "39344a", "1d1d32", "10182a"),
            "111526",
            7,
        )
        fill("M37 848Q169 879 515 812L534 941L485 871L189 922L65 919Z", "4d4659", 0.77)
        stroke(
            "M540 882L612 852L576 900M587 987L527 1115L561 1083M518 1220L609 1168", "525065", 8, 0.79
        )
        shape("M465 1222L592 1229Q613 1262 707 1271Q743 1277 742 1313H455Z", "151629", "0d1120", 7)
        stroke("M628 1260L694 1273M477 1300H731", "8e6249", 6)
        # Far sleeve and right elbow are kept apart even as the camera moves.
        shape("M353 459L476 506L551 543L686 537L715 571L603 634L447 621Z", "14182e", "101526", 5)
        shape("M627 550Q670 538 738 578L756 637H606Z", "e5985d", "592133", 6)
        with group(54, 530, 1, 1.9 * sin(5 * t) + beat * 1.5):
            shape(
                "M-91 28Q-87-69 25-63Q86-55 136 30L154 49L323 33L352 152L89 203Q-45 185-91 28Z",
                lg(70, -41, 123, 177, "384965", "23314c", "171f36"),
                "16172b",
                7,
            )
            stroke("M-65-28Q-6-100 77-31M124 77L171 53L281 41", "d8a978", 6)
            stroke("M-28 109L91 141L67 159M127 119L197 85", "151728", 7)
            shape("M304 24L418 13L432 132L321 156Z", "efce94", "312038", 5)
            oval(350, 96, 16, 16, "443039")
            oval(346, 92, 12, 12, "e7b152")
            shape(
                "M389 43Q472-18 551 18Q635 24 648 68L692 114Q693 137 647 129Q604 163 551 133Q497 143 408 106Z",
                lg(401, 42, 421, 131, "fff3a8", "c77453"),
                "532630",
                6,
            )
            stroke("M614 58Q663 79 666 130M555 44Q622 63 624 134M528 58Q551 94 552 131", "864041", 6)
            stroke("M407 42Q458 9 543 22", "ffe4a3", 6)
    grand()


def silhouettes(offset):
    rng = Random(1851)
    for j in range(2):
        for i in range(21):
            x = 95 * i - 161 + offset * (1 + 0.72 * j) + 49 * j
            y = 702 + 68 * j + rng.uniform(-21, 24)
            col = ("160f21", "0e0e1c")[j]
            oval(x, y + 91, 86, 61, col)
            oval(x, y, 42, 56, col)
            oval(x - 36, y + 8, 11, 19, col)
            if i % 3 == 1:
                oval(x + 12, y - 48, 28, 31, col)
            with group(x, y, rng.uniform(0.8, 1.14)):
                stroke("M-43 0Q-39-67 17-51", "e19959", 3.5, 0.41)


def recital(t):
    z = ramp(t, 32.68, 35.61)
    u = smooth(t, 32.18, 35.95)
    with camera(807 - 113 * z, 386 + 15 * z, 1.006 + 0.18 * u):
        setpiece(hall)
        at_piano(t)
        glow(574, 239, 493, "ffe0a3", 0.23)
        dust(t, 171, -63 * z)
    with layer(blur=3 + 2 * z):
        silhouettes(86 * z)
    rect(0, 724, 1600, 76, lg(0, 724, 0, 800, "170a1d00", "060c1bd6"))


def solo(t):
    spring = t > 70
    miss = not spring and t > 38
    u = ramp(t, *((78.06, 79.77) if spring else ((39.36, 40.89) if miss else (35.14, 37.24))))
    if spring:
        x, y, s = 436 - 24 * u, 57 - 118 * u, 1.17 + 0.46 * u
    elif miss:
        x, y, s = 329 - 54 * u, -117 - 68 * u, 1.78 + 0.13 * u
    else:
        x, y, s = 296 + 81 * u, 105 - 51 * u, 1.11 + 0.21 * u
    with layer(blur=12), camera(435 + u * 161, 265, 2.66):
        setpiece(hall)
    if spring:
        rect(0, 0, 1600, 800, lg(121, 224, 1379, 42, "ff9c3b5f", "fb8b5313"))
    with group(x, y, s):
        boy(t, stage_kid(t), dress=True, blue=0.28)
    glow(991, 217, 839, "feab4e", 0.22)
    with layer(blur=7 if miss else 4):
        with group(1450 + 220 * u, 681 + 46 * u + 107 * miss, 1.86 + 0.23 * u, 3):
            score_paper(t)
        with group(0, 703 + 48 * miss + 22 * spring):
            fill(
                "M-38 12L1054 12L1130 0L1712-3L1711 288H-50Z",
                lg(41, -2, 31, 99, "9e7e60", "262135", "0b1425"),
            )
            stroke("M0 9H1073L1154 0H1621", "f0ae5c", 4)
            line(0, 47, 1600, 47, "b97752", 3)
            glow(425 + 268 * u, 18, 252, "ffad4e", 0.41, 11)
    dust(t, 92, 37 * u)
    flare(1351 - 167 * u, -42, 763, 0.38)


def parent(idx, t=0, light=1):
    """A few designs for faces in the stalls. Side lighting from the stage."""
    colors = [
        ("a65a40", "df9061", "643647", "252136"),
        ("e29870", "f7c08a", "a34536", "3a2536"),
        ("ce7356", "e7a26e", "895058", "1a1d33"),
        ("754134", "a7664b", "532c3b", "15162b"),
        ("c8866c", "f3b988", "9b5148", "4d2635"),
        ("a96451", "cb866a", "65343c", "303141"),
    ]
    s, h, shade, dark = colors[idx % 6]
    fabric = ["804044", "264354", "544050", "42384b", "91372e", "2c474e", "693344", "52455e"][idx % 8]
    long = idx % 3 == 1
    angle = 1.7 * sin(t * 1.73 + idx) * light
    # Upholstery, shoulders and collar.
    rect(-140, 78, 278, 488, lg(0, 106, 0, 520, "873336", "4a1c2e", "25142a"), r=39)
    outline(-136, 84, 272, 467, "d99152", 3, 0.64, 34)
    with group(0, 7 + 3 * cos(t * 2 + idx), 1, angle):
        if long:
            oval(3, 83, 102, 179, dark)
        shape(
            "M-153 492L-145 242Q-136 164-40 145L29 138Q119 150 133 218L151 485Z",
            lg(-67, 168, 65, 383, fabric, "171a2c"),
            "141327",
            5,
        )
        line(-114, 182, -54, 154, "ffc380", 3, 0.69)
        shape("M-44 116L-41 174L-3 219L46 163L38 109Z", lg(-24, 126, 27, 225, shade, s), "29192b", 2)
        if idx % 2:
            stroke("M-57 155L-6 229L58 162", "dfa162", 9, 0.62)
        else:
            fill("M-46 151L2 211L-33 225L-77 164Z M50 148L3 212L40 229L74 157Z", "ccb195", 0.8)
        with group(1, 46, 1, angle * 1.5, pivot=(0, 19)):
            oval(0, -18, 84, 97, dark)
            oval(-73, 49, 19, 26, s)
            oval(73, 49, 19, 26, s)
            head = "M-72-15Q-63-73 3-71Q67-60 74 5L68 87L42 122Q14 151-24 133Q-64 111-71 80Z"
            shape(head, lg(-66, 2, 75, 93, h, s, shade), "31182b", 3)
            fill("M-70 12L-49 77L-28 84L-23 91L-52 88L-12 130L-42 121Q-73 101-70 56Z", shade, 0.74)
            for side in [-1, 1]:
                with group(side * 32, 42, side, sy=1):
                    stroke("M-17-20Q3-33 25-19", dark, 6)
                    if t and blink(t, 36.83 + 0.24 * (idx % 9), 76.38 + 0.23 * (idx % 11)) < 0.32:
                        stroke("M-16 6Q6 11 19 1", dark, 3)
                    else:
                        fill("M-18 6Q1-12 21 2Q5 16-18 6", "ffdcad")
                        oval(-3, -0.4, 8, 10, dark)
                        oval(-4, -4, 2.6, 2.3, "ffefbc")
                        stroke("M-18 5Q0-13 19 1", dark, 4)
                    if idx % 5 == 2:
                        ring(0, 3, 29, 23, "27162c", 5)
                    if long:
                        oval(45, 28, 5, 10, "efd179")
            if idx % 5 == 2:
                line(-5, 43, 5, 43, "211a2c", 4)
            fill("M-1 47L-10 78L9 79L14 74L4 71Z", shade)
            line(-1, 52, -3, 66, "ffe4a7", 3, 0.8)
            if idx % 4 == 2:
                fill("M-61 85L-46 90L-10 85L21 83L50 88L67 72Q60 132 12 141Q-39 147-61 85Z", dark, 0.76)
            stroke("M-20 97Q-4 111 21 95", "733343" if idx % 4 != 2 else h, 4.3)
            if idx % 3 == 1:
                fill("M-87-44L-14-106L51-71L92-21L79 70L48-17L47-45Q-29 29-86 30Z", dark)
                stroke("M-78 21Q-29 1 22-61", "c37a54", 4, 0.63)
            elif idx % 3 == 0:
                for j in range(7):
                    x = -76 + j * 25
                    oval(x, -29 - 32 * sin(j * 0.48), 35, 46, dark)
                stroke("M-99-44Q-93-75-69-74Q-42-109 6-94", "efa768", 4, 0.74)
            else:
                fill("M-81 0L-84-69L-68-54L-81-88Q26-125 79-59L82 7L44-35Q-32-14-81 0Z", dark)
                stroke("M-74-79Q-20-38 39-51", "da9a64", 4, 0.64)
    rect(-155, 325, 57, 164, "22192a", r=11)
    rect(91, 325, 57, 164, "22192a", r=11)
    line(-146, 331, -111, 331, "b77846", 4)
    line(107, 331, 136, 331, "b77846", 4)
    if idx % 2:
        with group(-6, 320 + 5 * sin(t * 3 + idx), 1, 11):
            rect(-69, -84, 143, 167, lg(0, -80, 7, 78, "f0d193", "a4795f"), r=3)
            text("OAK HILL", 0, -42, 21, "6e3b40", "book", 600, "center")
            for i in range(5):
                line(-53, -11 + i * 9, 58, -11 + i * 9, "986851", 2)
            star(0, 57, 19)
            for d in [-1, 1]:
                with group(78 * d, 41, d, sy=1):
                    oval(0, 0, 25, 33, s)


def stalls():
    rect(0, 0, 1600, 800, lg(0, 6, 140, 707, "1a142b", "773037", "261526", "442433"))
    for i in range(4):
        rect(
            9 + 500 * i,
            0,
            66,
            480,
            lg(11 + 500 * i, 379, 74 + 500 * i, 190, "3c172a", "be7445", "562331"),
        )
        oval(32 + 500 * i, 98, 26, 35, "ffeab2")
        pool(32 + 500 * i, 98, 198, 0.66)
    for i in range(38):
        x = 43 * i
        y = 31 + 13 * sin(i * 0.6)
        oval(x, y, 5, 4, "ffe5ae")
        glow(x, y, 24, "ffc786", 0.85)
    for j in range(3):
        scale = 0.41 + j * 0.103
        for k in range(16):
            x = (311 * k - 215) * scale
            y = 138 + j * 87 + 17 * sin(k * 73)
            if x > 1690:
                break
            with group(x, y, scale, (k % 3 - 1) * 6):
                parent(29 + j * 16 + k)
        rect(0, 121 + j * 89, 1600, 474, "0c1025", 0.52 - j * 0.061)
    rect(0, 515, 1600, 285, lg(9, 515, 64, 791, "1b1125", "422135", "965037", "442037"))
    for j in range(16):
        line(109 * j - 45, 512, 226 * j - 883, 800, "241123", 3, 0.63)
    for j in range(6):
        line(0, 599 + j * 32, 1600, 599 + j * 32, "ffc671", 2, 0.26)
    for i in range(12):
        line(0, 446 + i * 5, 1600, 446 + i * 5, "241227", 5)
    rect(0, 411, 1600, 117, "361529", r=8)
    line(0, 415, 1600, 415, "aa573a", 8)
    oval(894, 680, 330, 88, "ed9048", 0.32, 38)
    oval(952, 754, 317, 45, "ef8239", 0.18, 34)
    for x in [46, 378, 633, 1352]:
        line(x, 418, x, 534, "281527", 18)
    for v in [-1, 1]:
        with group(800, 12, v, sy=1):
            fill("M-809-42H-391L-72 773H-313Z", lg(0, 0, 0, 745, "ffce8330", "ffb25c02"))


def arrival(t):
    """The spring concert, seen from the same seat as the winter performance."""
    u = smooth(t, 76.49, 77.3)
    p = Acting(
        0.62,
        -0.48,
        blink(t, 77.21),
        -4 + 4.7 * u + 4 * sin(t * 5),
        0.16,
        0.54 + 0.62 * u,
        0.16,
        3 * sin(t * 7),
        0.14,
        5 + 9 * u,
    )
    with group(1110, 162, -0.459, sy=0.459):
        chair_back()
        dad(t, p, (0.18 * u, 0.07), blue=0.18)
        legs()
        chair_front()
        with group(496 + u * 12, 551 - 168 * u, 0.72, -6 + 4 * sin(t * 7) * u):
            rose(t)
        with group(35, 694, 1, -13 * u, pivot=(35, 694)):
            resting_hand(t)


def front_row(t):
    spring = t > 70
    u = ramp(t, 76.24 if spring else 37.06, 78.31 if spring else 39.47)
    v = smooth(u, -0.21, 1.26)
    focus = smooth(t, 37.05, 37.8)
    cx = 895 + 76 * v if spring else 667 + 154 * v
    cy = 430 - 42 * v if spring else 372 + 101 * v
    zoom = 1.21 + 0.35 * v if spring else 1.09 + 0.38 * v
    with camera(cx, cy, zoom):
        with layer(blur=3.4 if spring else 3.3 + 2 * focus):
            setpiece(stalls)
        with layer(blur=2.6 if spring else 0.62 + 2.6 * focus):
            for j, x in enumerate([-33, 276, 572, 1381, 1678]):
                with group(x, 219 + j % 2 * 24, 0.98):
                    parent([3, 2, 1, 5, 0][j], t)
        if spring:
            oval(1011, 718, 273, 58, "160f1e", 0.74, 21)
            arrival(t)
        else:
            # Evan's eyeline lands in this deliberately vacant space.
            with group(986, 665, 1.14, 0, sy=0.48):
                ring(0, 0, 79, 77, "cc9264", 6, 0.55)
                stroke("M-39 25Q-18 78 16 31M-21-20L-13 9H25L35 30L45 24M-16-6H1", "efb368", 8, 0.66)
                oval(-27, -38, 9, 9, "f4c66f", 0.71)
        with layer(blur=1.7 if spring else 5 * (1 - focus)):
            line(682, 567, 682, 728, "181429", 26)
            line(677, 569, 677, 726, "d59454", 4)
            with group(749, 536, 0.716, -4 + sin(t * 1.6)):
                pass_card(t)
        glow(822, 535, 471, "ffa04a", 0.21)
        glow(1354, 94, 631, "ffcc76", 0.21)
    with layer(blur=12):
        fill("M-100 886L-83 493L126 524L397 767L837 796L939 920Z", "130e1f")
        fill("M1403 821L1538 623L1697 648L1700 850Z", "0c0e1c")
    dust(t, 95, -117 * u)
