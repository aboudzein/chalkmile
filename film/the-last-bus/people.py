"""Original character rigs. The actors' eyes, breaths and jaws are keyed independently."""

from math import cos, sin

from ink import (
    H,
    W,
    bound,
    clip,
    fill,
    glow,
    group,
    lg,
    line,
    north,
    oval,
    pulse,
    rect,
    ring,
    shape,
    stroke,
)
from nadia import call_pose, cradling_hand, expression, far_sleeve, hold, nadia_mouth, phone_arm, rotate

INK = "151421"
LIP = "5b242e"


def eye(
    x, y, scale, wide, dx, dy, blinkval=1, worry=0.3, far=False, child=False, light=0, cool_iris=False
):
    b = bound(blinkval)
    with group(x, y, scale, -3 if not far else -6, sy=scale):
        dx = dx * (12 if not child else 9)
        dy = dy * (9 if not child else 10)
        ht = (38 if child else 25) * b * wide
        lower = (14 if child else 9) * b
        a = 9 * (1 - b)
        eyelid = f"M-48 -4 Q-4 {-2 * ht + 2 * a} 43 1"
        bottom = f"M-48 -4 Q-3 {2 * lower + 2 * a} 43 1"
        opening = eyelid + f"Q-3 {2 * lower + 2 * a}-48-4Z"
        oval(-1, 3, 55, 38, "803239", 0.22, 13)
        stroke(f"M-46-15Q-5 {-ht * 1.86 - 15 + a} 34 -12", "7b403c", 2.2, 0.7)
        if b > 0.06:
            with clip(opening):
                rect(-60, -60, 116, 115, lg(0, -30, 0, 14, "665054", "c5a38b", "f3d5ab"))
                r = 25 if child else 20.5
                oval(dx, dy - 5, r + 2, r + 2, INK)
                iris = ("152534", "45706c", "a2cabc") if cool_iris else ("1d1923", "6e3931", "c4793e")
                oval(dx, dy - 5, r, r, lg(0, dy - 17 if cool_iris else dy - 7, 0, dy + r, *iris))
                pupil = 0.56 if cool_iris else 0.68
                oval(dx, dy - 7, r * pupil, r * (pupil + 0.14), "110f1b")
                # The desk lamp stays visible in the pupil as Evan looks up at Mark.
                glint = max(dy - 14, -ht * 0.58) if cool_iris else dy - 14
                oval(dx + 7, glint, r * 0.29, r * 0.23, "fff1cc", 0.94)
                oval(dx - 8, dy + 5, 2, 1.8, "ffc885", 0.9)
                if light > 0:
                    oval(dx + 9, dy - 2, 2.6, 6, "b2f5e6" if cool_iris else "ffcd79", light)
                stroke(eyelid, "200f20", 11, 0.35)
        stroke(eyelid, "371c26", 6 if not child else 4.5)
        stroke(eyelid, "241524", 3)
        if b > 0.08:
            stroke(bottom, "682e30", 1.75, 0.86)
            stroke(f"M-23 {lower - 2 + a}Q-6 {lower + 2 + a} 12 {lower - 1 + a}", "ffd198", 2, 0.75 * b)
        if not child:
            if not far:
                fill(f"M-31 {-ht * 0.59 - 2 + a * 0.5}L-54-9L-45-1Z", "301624")
                stroke("M-38 14Q-12 29 18 20", "8f443f", 2, 0.64)
                stroke("M-32 23Q-21 29-9 28", "93483d", 1.5, 0.55)
            else:
                stroke("M38-3L49-9", "291620", 3)
        # Brow lifts toward the bridge.
        edge = -1 if far else 1
        with group(0, -49 + 8 * (1 - b), edge, sy=1):
            q = 11 * worry
            shape(
                f"M-56 {10 + q} Q-42 {-8 + q} -23 {-9 + q * 0.7} Q-13 {-10 + q * 0.6} 24 {-4 - q} L43 {-9 - q} Q45 {2 - q} 37 {5 - q} Q21 {11 - q} -16 {2 + q * 0.8} Q-34 {q} -56 {10 + q}Z",
                "3d2430" if not child else "49272a",
                "2b1725",
                1.5,
            )
            stroke(f"M-38 {2 + q}Q-28 {-6 + q} 0 {-3 + q * 0.1}", "804040", 1.5, 0.6)


def mouth(x, y, scale, op, roundness=0.15, sad=0.45, child=False):
    op = bound(op)
    a = 3 + 23 * op
    w = (39 if child else 45) * (1 - 0.43 * roundness * op)
    h = sad * 8
    with group(x, y, scale, -5):
        # Relaxed lip corners, inner shadow, teeth and tongue.
        if not child:
            fill(
                f"M{-w - 4} {h}Q-15 -12 3 -6Q15-14 {w} {h - 1}Q14 {16 + a} -22 {10 + a}Z",
                "a04b43",
                0.76,
            )
        opening = f"M{-w} {h}Q-12 {-4 - 6 * op} 4 {-2 - 5 * op}Q16 {-5 - 4 * op} {w} {h}Q7 {1.9 * a - h} {-w} {h}Z"
        if op > 0.09:
            with clip(opening):
                rect(-60, -20, 120, 74, "361724")
                if op > 0.22:
                    oval(4, a - 1, 27, a * 0.4, "b1524d")
                if op > 0.16 and roundness < 0.82:
                    oval(0, -5, w * 0.92, 7.5, "f5d4b2", 0.91)
        stroke(f"M{-w} {h}Q-10 {-6 - 4 * op} 5 {-2 - 4 * op}Q16 {-4 - 5 * op} {w} {h}", LIP, 3.1)
        if op > 0.1:
            stroke(f"M{-w} {h}Q8 {1.9 * a - h} {w} {h}", "672432", 2.3)
        stroke(f"M-18 {8 + a}Q-5 {12 + a} 8 {9 + a}", "ffc095", 2.3, 0.74)
        stroke(f"M-20 {20 + a}Q-4 {24 + a} 14 {20 + a}", "713438", 3, 0.61)


def ear(stud=True):
    shape(
        "M119 264Q96 219 72 244Q56 261 75 302Q93 338 114 314Q121 303 119 264Z",
        lg(71, 241, 116, 315, "ae6a55", "773c42", "cb7957"),
        "432634",
        3,
    )
    stroke("M80 281Q74 248 87 251Q100 251 103 271Q85 261 89 288L102 296", "5f2b34", 5)
    stroke("M81 256Q91 249 100 268M87 309Q95 319 105 314", "f6a87c", 2)
    if stud:
        oval(103, 316, 6, 7, "eac88a")
        oval(103, 314, 2, 2.5, "fff7d7")


def adult_face(t, op, roundness, bl, look, concern, light, maya, turn=0):
    if maya:
        turn = 0
    comfort, hope, wince, read, ache = expression(t)
    look_down = pulse(t, 7.42, 8.06, 8.7, 9.41) + pulse(t, 66.31, 67.41, 70.21, 70.99)
    drop = 0 if maya else read * 13 + look_down * 9 - 3.4 * hope
    jaw = 0 if maya else 7.5 * op + 1.5 * ache
    face = f"M93 253Q96 66 208 50Q310 20 374 121Q403 174 389 244Q400 276 394 318C383 369 361 414 {321 + turn * 14} {459 + jaw}Q{287 + turn * 10} {493 + jaw} {255 + turn * 11} {483 + jaw}Q176 458 124 374L96 310Z"
    # A hint of jaw motion follows the speech.
    with group(0, -op * 1.6, 1, sy=1 + 0.012 * op):
        base = (
            ["5e3642", "a15045", "d47b55", "f5bd7b"]
            if not maya
            else ["533345", "975044", "cd774f", "f3a96a"]
        )
        shape(face, lg(119, 355, 396, 152, *base), "241b2b", 3.4)
        with clip(face):
            fill(
                "M245 62Q106 120 183 202Q128 237 175 283C169 323 218 335 213 362Q201 395 283 483L104 461L68 283L123 100Z",
                "472839",
                0.42,
            )
            fill("M207 100Q332 38 391 206L429 212L367 78L228 37Z", "6f3135", 0.43)
            fill(
                "M297 155Q328 172 351 183Q312 197 317 246L327 294L291 315L294 252Q278 196 297 155Z",
                "f4a66c",
                0.61,
            )
            with group(19 * turn, drop * 0.87):
                fill(
                    "M257 229Q239 252 171 237L135 254Q163 217 194 211Q242 203 266 206Z", "753a42", 0.75
                )
                fill("M323 210Q359 193 393 196L391 226L336 239Z", "7c3a3a", 0.69)
                oval(240, 310, 58, 29, "e75139", 0.35, 22)
                oval(380, 289, 36, 18, "f27741", 0.44, 11)
                fill("M332 214L347 277Q346 289 365 300L344 306L326 298L323 247Z", "f8ac6c")
                fill(
                    "M318 232L302 307Q294 318 308 328L333 335L353 321L362 307L327 315Z", "9f443a", 0.74
                )
                fill("M311 310L330 298L357 301Q369 318 335 320Z", "db764c")
                stroke("M340 287L359 302Q365 307 359 311", "ffcf8c", 3.3)
                stroke("M304 313Q298 324 311 327M327 328Q341 321 347 322", "672331", 3.2)
            fill("M253 412L303 405Q315 405 334 424L316 449Q289 470 269 463Z", "f99867", 0.23)
            stroke("M331 335L330 345", "9b4e3d", 2, 0.48)
            stroke("M361 340Q373 356 369 368", "9a4537", 2.7, 0.57)
            line(275, 345, 268, 357, "9c533f", 2, 0.5)
            # A narrow direct light along the far edge and reflected station bounce.
            fill(
                "M364 121L392 134L410 358L332 451L306 465Q385 363 382 309L379 271L383 219Z",
                "ffb159",
                0.47,
            )
            stroke("M380 143Q396 183 385 243Q405 296 381 352L357 399", "ffd993", 5, 0.68)
            fill("M92 327L117 299Q141 412 255 481Q130 448 92 327Z", "527796", 0.46)
            glow(399, 239, 218, "ff9c4b", light * 0.6)
            if not maya:
                glow(202, 399, 183, "84ccfb", 0.26 * read)
                for u, v, r in [
                    (190, 306, 2),
                    (212, 295, 1.9),
                    (242, 298, 2.3),
                    (264, 289, 1.6),
                    (249, 315, 1.8),
                    (227, 311, 1.1),
                    (304, 287, 1.2),
                    (376, 295, 1.5),
                    (231, 289, 1.2),
                    (365, 305, 1.7),
                    (161, 330, 1.4),
                    (347, 290, 1.2),
                ]:
                    oval(u, v, r, r, "873335", 0.51)
            else:
                oval(247, 315, 3.1, 3.1, "642634", 0.8)
            dx, dy = look
            if maya:
                eye(224, 247, 1.12, 0.97, dx, dy, bl, concern, light=light)
                eye(355, 234, 0.75, 1.16, dx - 0.1, dy, bl, concern, True, light=light)
                mouth(301, 381, 1.1, op, roundness, 0.3 + concern * 0.44)
            else:
                # Her lids follow the glance down and lift as she hears “one room”.
                lid = 1 - 0.23 * read - 0.23 * look_down - 0.11 * wince - 0.14 * comfort + 0.16 * hope
                brow = concern + 0.18 * ache - 0.34 * comfort - 0.08 * hope + 0.17 * wince
                dx = dx * 1.23 + 0.038 * sin(3.91 * t)
                dy = dy + 0.12 * look_down - 0.11 * hope
                # The near and far eye change in apparent width as the head turns.
                with group(18 * turn, drop):
                    eye(224, 247, 1.12 + 0.083 * turn, 0.87 * lid, dx, dy, bl, brow + 0.04, light=light)
                    glint = light * bl
                    stroke("M194 265Q211 269 227 266", "ffcc90", 2, glint)
                    oval(200, 267, 4, 2.2, "fff2b4", 0.76 * glint)
                    wet = pulse(t, 31.88, 35.82, 70.4, 73) * (0.12 + 0.8 * ache)
                    oval(201, 267, 6, 2.6 + 2 * ache, "ffd497", 0.54 * wet * bl)
                    oval(199, 267, 2, 1.6, "fff6d6", wet * bl)
                    line(221, 251, 228, 251, "a5e2fd", 2.1, read * bl)
                with group(12 * turn, drop * 0.9):
                    eye(
                        355,
                        234,
                        0.75 - 0.088 * turn,
                        1.16 * lid,
                        dx - 0.12,
                        dy,
                        bl,
                        brow + 0.11 * sin(t * 1.25),
                        True,
                        light=light,
                    )
                nadia_mouth(t, op, roundness, concern, turn, drop)
    ear()


def hair_back(maya, sway):
    if maya:
        fill(
            "M97 338Q-29 306-8 155Q-31 43 92-5Q165-38 291 6L373 69L406 159L262 97L130 263Z",
            lg(10, 31, 163, 313, "172338", "512b31", "181a2d"),
        )
        with group(57, 29, 1, sway * 0.38):
            shape(
                "M-75 29C-143-117 34-157 71-82Q137-40 74 52L-36 77Z",
                lg(-83, 12, 63, -68, "152439", "442329", "793b31", "be693e"),
                INK,
                3,
            )
            for n in range(5):
                with group(-5 + n, 0, 1, 6 * n):
                    stroke("M-74-48Q-80-108-5-108Q50-108 61-62", "d88745", 2, 0.43)
            stroke("M-28 39Q8-9 77-37", "de8945", 14)
            stroke("M-28 36Q8-13 77-40", "ffe59d", 2.7)
    else:
        fill(
            "M67 451Q-80 410-30 287C-86 192-24 42 64 34Q145-52 282-10C393 5 444 86 378 174L115 350Z",
            lg(-55, 335, 300, -6, "1e2337", "101522", "201923", "4a2430"),
        )
        for x, y, r in [
            (45, 343, 74),
            (25, 381, 58),
            (-9, 320, 56),
            (3, 276, 50),
            (44, 189, 78),
            (28, 429, 48),
            (78, 390, 62),
            (100, 456, 61),
            (39, 488, 66),
            (-20, 469, 42),
        ]:
            with group(x + sway * (y - 100) / 96, y, 1):
                oval(0, 0, r, r * 1.27, lg(-r, -15, 0, 42, "30455b", "1c2135", "141827"))
                stroke(
                    f"M{-r * 0.72} {-r * 0.5}Q{-r * 1.15} {r * 0.16} {-r * 0.4} {r * 0.86}",
                    "4e6e7b",
                    2,
                    0.42,
                )


def hair_front(maya, sway):
    if maya:
        h = "M84 244Q30 263 19 200Q-14 158 3 103C31-2 183-52 267 0Q396-6 407 131Q377 111 369 84Q298 100 230 132C198 147 145 133 137 222Q131 267 154 311Q112 286 106 245Z"
        shape(h, lg(10, 206, 335, -6, "162032", "402630", "603032", "a45940"), INK, 3)
        fill("M377 92Q334 54 275 80Q179 132 117 113Q185 154 234 124Q321 81 377 92Z", "2c1a28", 0.77)
        stroke("M202-8Q329-7 379 51Q400 73 407 114", "ffb66a", 4, 0.76)
        for n in range(5):
            with group(49 + n * 4, 9 + n * 8, 1, 3 * n):
                stroke("M-34 121C-4-13 152 12 217-22", "c4714e", 2, 0.38)
        stroke("M60 192L115 118", "fdaf47", 9)
        stroke("M70 205L124 131", "ee905d", 6)
        stroke("M381 81Q348 65 320 98Q299 118 253 132", "70352e", 3)
    else:
        shape(
            "M58 251Q1 259-7 202Q-45 150 5 110Q-3 47 91 22Q121-23 201-18C263-42 324 0 336 25Q420 27 414 128Q409 156 418 174Q385 168 365 122L337 94Q312 84 278 77Q244 91 204 129Q162 149 151 188Q125 252 155 307Q120 281 112 230L94 241Z",
            lg(9, 191, 283, -33, "1b2436", "121824", "1c1823", "6e3932"),
            INK,
            3.2,
        )
        fill("M32 134Q53 46 146 53Q174 9 273 37L231 63Q178 71 137 99Q93 111 44 168Z", "4d3032", 0.67)
        fill("M281 65C225 39 205 126 155 115Q61 88 68 207Q73 139 142 152Q183 153 229 111Z", "101724")
        for n in range(4):
            with group(2 * n, 6 * n, 1, -2 * n):
                stroke("M15 130C54 34 141 95 186 42Q225-4 291 32", "865042", 2, 0.56)
        stroke("M136 10Q171-20 199-15C249-40 306 0 336 24Q401 26 411 103", "f2a559", 5, 0.85)
        stroke("M274 38Q299 62 327 65Q362 78 373 126", "d47943", 4, 0.85)
        with group(294, 70, 1, sway * 1.6):
            stroke("M-5 0C-37 75-143 22-128 196C-170 82-44 63-5 0", "291727", 3.6)
            stroke("M-4 1C-71 49 69 72 10 163", "39202a", 3.6)
            stroke("M6 5C-43 41 70 79 16 164", "cb7445", 1.7, 0.76)
        stroke("M360 101Q388 152 409 153Q443 166 411 224", "512533", 3.3)
    stroke("M155 306Q174 350 145 376", "201625", 2, 0.88)


def lenses(light):
    for x, y, d in [(229, 249, 1), (363, 235, 0.78)]:
        with group(x, y, d, -6, sy=1):
            g = "M-74-36Q-2-65 73-35L67 2C65 45 24 62-20 56Q-60 49-68 8Z"
            fill(g, lg(0, -44, -12, 38, "66caee4a", "ffedc800", "ffd3831e"))
            with clip(g):
                fill("M-81-52L-10-53L-97 31Z", "fff5da", 0.17)
                with group(-105 + light * 100, 0):
                    fill("M70-75H105L9 68H-27Z", "fffcd1", light * 0.16)
                    fill("M116-75H123L32 68H24Z", "fffcd1", light * 0.29)
            stroke(g, "321728", 7.2)
            stroke("M-71-37Q-1-64 69-35", "996356", 1.9, 0.84)
            stroke("M-48 40Q-17 70 37 49", "df9361", 2)
    stroke("M296 219Q305 208 310 215M157 214L79 229", "251a2a", 8)
    stroke("M153 211L84 222", "dfac64", 2)


def headset():
    stroke("M107 218Q66 63 84-1Q109-51 203-23", "101522", 30)
    stroke("M103 221Q61 53 80 2Q101-51 199-25", "466577", 6)
    stroke("M95 197Q62 71 76 12", "bcdae0", 2, 0.8)
    shape("M46 192L85 173L125 193Q149 253 125 308L59 335L30 289Z", "212737", INK, 6)
    oval(84, 252, 58, 79, "0d1220")
    oval(75, 252, 45, 66, lg(24, 217, 122, 262, "668896", "293648", "122235"))
    oval(75, 252, 39, 58, "172130")
    oval(78, 253, 28, 46, "243649")
    stroke("M62 198Q35 210 34 261", "9bc5c8", 4, 0.56)
    north(79, 253, 17, "b1bcb1")
    stroke("M74 312C71 398 101 502 45 632", "0e192a", 5)
    stroke("M92 288Q95 388 246 401", "0b1828", 11)
    stroke("M94 287Q100 384 246 397", "799196", 2.7)
    oval(91, 296, 13, 15, "121e28")
    with group(258, 401, 1, 7):
        rect(-26, -13, 55, 26, "111926", r=11)
        rect(-21, -9, 45, 6, "536979", 0.53, r=5)
        oval(13, 1, 4, 3, "faa253")
        glow(13, 1, 18, "ff803a", 0.45)


def uniform(maya):
    shape(
        "M-209 1152L-192 692Q-179 592-103 560L115 459L237 467L419 552Q456 562 487 706L530 1166Z",
        lg(
            -124,
            619,
            437,
            647,
            *(
                ["1c2733", "27434a", "3b6460", "71483b"]
                if maya
                else ["1c3448", "22535a", "0c2d40", "465457"]
            ),
        ),
        INK,
        4,
    )
    fill("M11 558L91 475L279 492L404 572L278 813L95 661Z", "132231")
    # Neck
    fill(
        "M94 307L230 400L236 543L265 624L144 565L81 507Z",
        lg(215, 434, 173, 564, "512632", "a5523f", "ce8057"),
    )
    fill("M107 336L233 387L222 498L158 454Z", "572638", 0.78)
    if maya:
        fill(
            "M68 509L114 542L242 610L283 523L344 569L282 1050L170 851Z",
            lg(167, 513, 243, 798, "fff0ce", "d7b7a0", "744d45"),
        )
        fill("M57 448L-16 509L62 675L167 609L241 638Z", "4a766b")
        fill("M279 483L251 599L334 633L329 530Z", "64a085")
        fill("M-5 519L48 620L12 695L132 726L283 1019L94 875L-117 564Z", "274858")
        stroke("M71 536L266 940L313 582", "112c38", 20)
        stroke("M80 546L266 925L313 585", "e0a357", 3)
        rect(219, 904, 117, 138, "708d84", r=10)
        north(277, 945, 20, "173a43")
    else:
        shape(
            "M53 398Q57 445 109 470L233 532L307 499Q321 540 353 582L302 686Q237 642 172 642Q111 642-9 551L1 447Z",
            lg(50, 427, 194, 683, "934038", "b34d35", "582237", "2b2030"),
            "352132",
            3,
        )
        fill("M18 455Q72 524 242 569L308 513Q243 597 168 581L93 545L194 631L74 569Z", "592237", 0.76)
        stroke("M50 445Q81 492 186 527M161 620Q139 611 62 555", "dd7951", 4, 0.5)
        shape(
            "M-201 720L-202 495L-141 436L-12 417L55 542L133 706L182 1196L-14 994L-160 987Z",
            lg(-109, 468, 55, 757, "44717a", "284d60", "0f2a40"),
            "10212d",
            4,
        )
        fill("M-200 509L-127 468L-43 462L36 592L-83 496Z", "559299", 0.76)
        stroke("M-155 540L-61 494L66 714L113 1077", "54919a", 4)
        stroke("M-142 536L-70 509L51 711L98 1089", "0b1a2e", 8)
        stroke("M300 691L344 549L411 564L469 641", "dd8f55", 4)
    stroke("M-196 697Q-175 628-117 610Q-28 626-17 719L3 867", "0a1a2d", 9, 0.78)
    stroke("M-164 662Q-147 631-104 626", "6f98a2", 5, 0.75)
    fill("M-170 787L-49 717L-96 788L-66 800L-141 818Z", "0f2337", 0.83)


def sleeping_noor(t, hug, tuck):
    # Curled into Nadia's shoulder. Knit cap and a stuffed rabbit.
    breath = sin(2.44 * t + 0.5)
    with group(-5 * hug, 2.7 * breath + 4 * tuck, 1, 4 + 0.7 * breath + 2 * hug - 1.6 * tuck):
        shape(
            "M-58 13Q-48-132 85-115C232-79 223 82 177 133Q133 175 17 133Q-63 118-58 13Z",
            lg(-30, -7, 150, 131, "ed9f6b", "be6252", "552839"),
            INK,
            3,
        )
        fill("M-28-71Q-63-25-54 29Q-46 63-14 78L47 76Q79 56 69-8L28-83Z", "ffaa70", 0.45)
        fill("M-24 8Q-43 30-35 37L-18 42Z", "ba5340")
        stroke("M-34 38L-27 42", "863039", 3)
        oval(33, 38, 27, 17, "ae383e", 0.6, 9)
        stroke("M-4 4Q13 19 42 3M-45-7L-33-3", "461e2a", 4.4)
        stroke("M31 8L39 11M37 6L45 7", "461e2a", 2.6)
        stroke("M-26 64Q-16 72-5 70", "773039", 3)
        fill("M-59-5Q-13-30 15-34L2-11Q35-14 49-44Q53 11 92 26L105 80L194 44L133-91L-28-96Z", "291624")
        oval(89, 32, 13, 21, "d77b5c")
        # Knitted plum hat, individual raised ribs.
        oval(201, -111, 60, 58, lg(178, -149, 220, -71, "ffc39b", "c36e6d", "572e50"))
        shape(
            "M-34-88C-21-179 86-210 167-151C242-110 246-21 166 79L52-30Z",
            lg(159, -157, 67, 24, "e7a185", "b55f69", "623754", "522b46"),
            INK,
            2.4,
        )
        for i in range(11):
            x = 87 + i * 6
            stroke(f"M{x} -145 Q{-80 + 35 * i} -127 {i * 19 - 24} {-61 + i * 9}", "e19bab", 2.3, 0.34)
        shape(
            "M-76-22Q-41-135 65-99Q177-66 189 42L164 80L129 57Q107-8 43-27Q-14-51-53-9Z",
            lg(44, -119, 81, 67, "c27377", "954f62", "693650"),
            "392039",
            3,
        )
        for i in range(16):
            a = -2.92 + i * 0.167
            line(
                51 + 121 * cos(a),
                20 + 120 * sin(a),
                50 + 78 * cos(a),
                27 + 79 * sin(a),
                "f0aaa1",
                4,
                0.29,
            )
        stroke("M-53-64Q-8-128 81-92Q173-60 186 26", "ffbb91", 3.3, 0.73)
        glow(-46, 18, 100, "ff9858", 0.23)
    # As the thumb comes up, the seam moves with it and settles under her chin.
    fold = pulse(t, 67.79, 68.62, 68.94, 70.21)
    with group(-3.6 * fold, -17 * fold, angle=-2.11 * fold):
        shape(
            "M-117 64Q-6 97 46 113Q109 127 169 72Q201 43 248 24Q331 99 356 338L337 572H-70L-73 314Q-166 174-117 64Z",
            lg(42, 77, 142, 410, "ac7484", "694161", "442842", "281e38"),
            INK,
            4,
        )
        fill("M-107 112L74 160L267 87Q163 169 28 206L-99 164Z", "512c48")
        stroke("M-104 154Q56 222 256 111M-125 172Q33 250 291 121", "b86578", 8, 0.58)
        stroke("M-110 89Q72 152 137 115Q176 102 245 41", "ffbc86", 5, 0.79)
    with group(
        -55 + 7 * hug, 192 + 2 * breath - 13 * hug - 9 * fold, 0.96, -12 + 4 * tuck + 2 * breath
    ):
        for x, n in [(-24, -17), (18, 16)]:
            with group(x, 1, 1, n):
                oval(0, -42, 16, 55, "d6bc98")
                oval(0, -44, 8, 43, "c58771")
        oval(0, 5, 55, 49, "b58c70")
        oval(0, 4, 49, 41, lg(-30, -37, 47, 38, "fce3bf", "a27661"))
        for x in [-24, 19]:
            oval(x, 0, 5, 6, "271e2d")
            oval(x - 1, -2, 1.6, 1.6, "e4d3bf")
        stroke("M-8 14L3 25M2 14L-8 22", "7e5244", 2.6)
        oval(4, 74, 37, 50, "93735e")


def adult(
    t,
    maya=False,
    op=0,
    roundness=0,
    bl=1,
    look=(0, 0),
    concern=0.6,
    light=0.3,
    tilt=0,
    turn=0,
    phone=1,
    noor=True,
):
    breath = sin(t * (1.44 if maya else 1.58))
    drift = 1.6 * sin(2.6 * t) + 0.8 * sin(3.8 * t)
    y = breath * 3.6 + 1.7 * op
    with group(turn * 6, y * 0.59, 1, breath * 0.3):
        uniform(maya)
    with group(184 + turn * 18, 401 + y + 2 * drift, 1 + 0.035 * turn, tilt, pivot=(184, 401), sy=1):
        hair_back(maya, drift)
        # The coiffure wraps behind the jaw but in front of the distant shoulder.
        adult_face(t, op, roundness, bl, look, concern, light, maya, turn)
        hair_front(maya, drift)
        if maya:
            lenses(light)
            headset()
    if noor and not maya:
        hug, tuck = hold(t)
        with group(
            319 + turn * 5 - 15 * hug, 623 + y * 0.82 - 15 * hug, 0.86, 1.3 + 0.5 * breath - 2.4 * hug
        ):
            far_sleeve(hug, tuck)
            sleeping_noor(t, hug, tuck)
            cradling_hand(t, hug, tuck)
        with group(0, y * 0.6):
            # The near arm is either resting across her lap or lifting the phone.
            if phone <= 0:
                shape(
                    "M-171 732L-66 766L5 888L321 842L366 999Q172 1026-91 1005Q-182 999-171 732Z",
                    lg(-61, 745, -38, 1012, "264861", "265063", "101f33"),
                    "0b192b",
                    5,
                )
                shape(
                    "M221 871Q256 860 302 839L371 799Q428 779 409 811L382 830L467 812Q526 806 511 837L479 850Q546 840 526 870L491 886Q536 884 515 911L461 935Q479 965 378 973L285 975Z",
                    lg(302, 803, 337, 980, "ffc58b", "d77b58", "7e343a"),
                    "472330",
                    4,
                )
                stroke("M380 830L334 851M480 850L396 871M492 886L402 904M461 936L397 941", "833437", 4)
                shape("M175 866L260 844Q299 888 301 989L201 1006Z", "1d4151", "10192b", 4)
                stroke("M241 862Q275 904 275 982", "517d85", 5)
    if phone > 0 and not maya:
        dx, dy = rotate((92 - 184) * (1 + 0.035 * turn), 272 - 401, tilt)
        ear = 184 + turn * 18 + dx, 401 + y + 2 * drift + dy
        pose = call_pose(t, ear, tilt, turn, (-109 + turn * 6, 602 + y * 0.59), light)
        phone_arm(pose)


def preview_people(t):
    rect(0, 0, W, H, lg(0, 0, 0, 800, "0e2436", "314552", "b2693d", "101827"))
    glow(892, 452, 430, "f79947", 0.85)
    for i in range(2):
        with group(124 + 1309 * i, 135, -0.95 if i else 0.99, sy=0.99):
            adult(t, i, i * 0.56, 0.4, 1, (0.5, 0.4), 0.83, 0.6, 6 - 11 * i)


def sami(t, op=0, roundness=0, bl=1, look=(0, -0.3), concern=0.55, light=0.48, tilt=-8, turn=0):
    # Mustard rain jacket.
    fill(
        "M-121 892Q-145 589 4 508L118 453Q218 468 326 505L439 604L459 903Z",
        lg(-63, 545, 393, 814, "7f4933", "e88a2e", "eea536", "72442c"),
    )
    shape(
        "M137 351L243 361L246 517L186 568L103 507Z", lg(169, 403, 138, 549, "5a2432", "b85437"), INK, 3
    )
    fill("M32 722L109 557L317 469L336 547L299 798L199 881Z", "22303a")
    shape(
        "M-151 658Q-211 508-98 441L17 375Q64 375 101 432L119 482Q253 517 306 567L358 948L105 792L-93 736Z",
        lg(-88, 563, 322, 450, "623d32", "b96528", "e19327", "ffb338", "ffdd70"),
        INK,
        4,
    )
    fill("M-121 525Q-31 473 30 456L102 503L221 542L102 541L30 498L-85 529L-151 593Z", "64332c", 0.65)
    fill("M-85 448L13 390L66 417L-86 490L-132 520Z", "ffca54", 0.66)
    stroke("M-142 501L-39 451L34 405L73 422", "9cb397", 4, 0.77)
    stroke("M103 493L275 574L334 890", "4b2b29", 9)
    stroke("M92 482L270 561L329 872", "ffd573", 3)
    shape("M257 525L325 480Q358 457 364 525L384 658L326 762L295 565Z", "a85323", "532d28", 3)
    stroke("M309 553Q352 481 363 528", "ffd260", 8)
    for x, y in ((166, 564), (298, 615), (351, 543)):
        oval(x, y, 13, 14, "643a29")
        oval(x + 1, y - 2, 11, 11, "d49643")
        ring(x + 2, y - 3, 8, 8, "ffcf6a", 2)
    with group(216, 651, 1, -13):
        rect(0, 0, 53, 13, "c1d0b3", r=4)
        rect(0, 18, 53, 8, "c1d0b3", r=3)
    # Sleeves and cuffs.
    shape(
        "M-106 827Q-145 636-65 588Q16 546 56 652L185 786L155 902Z",
        lg(-35, 615, 52, 791, "f09d30", "b46929", "83412a"),
        "502932",
        3.5,
    )
    fill("M-100 656L-70 601L-15 585L24 613L-32 625L-74 687Z", "ffc351", 0.53)
    fill("M-72 736L55 700L12 745L114 723L-42 793Z", "7a3422", 0.72)
    fill("M-108 678L57 647L69 661L-108 693Z", "aabeaa")
    fill("M-107 698L70 667L75 675L-107 706Z", "9fafa0")
    shape(
        "M286 784Q329 757 374 757Q410 756 388 782Q478 779 462 817Q440 850 361 848L260 853Z",
        lg(361, 754, 367, 844, "ffc07d", "d77950", "7c3635"),
        "562c2d",
        4,
    )
    stroke("M389 783L357 788M459 805L404 810M444 829L397 831", "984135", 3)
    shape(
        "M-98 760Q-75 810 215 749L253 875Q13 922-91 866Z",
        lg(0, 766, 8, 894, "db8029", "ab4c20", "6e3633"),
        "673231",
        4,
    )
    shape("M186 767L268 737L320 857L212 889Z", "854320", "4d2625", 4)
    shape(
        "M256 757Q290 743 350 748Q427 741 416 765L388 779Q428 783 424 798L402 812Q431 837 373 848L303 845Z",
        lg(345, 753, 345, 844, "f89c6c", "d87851", "8c4540"),
        "5c3334",
        4,
    )
    stroke("M397 777L352 782M404 812L360 813", "913636", 4)
    sami_head(t, op, roundness, bl, look, concern, light, tilt, turn)


def sami_head(
    t, op=0, roundness=0, bl=1, look=(0, -0.3), concern=0.55, light=0.48, tilt=-8, turn=0, wet=True
):
    bob = 3.2 * sin(t * 2.19)
    with group(169 + turn * 12, 405 + bob + op * 4, 1 + 0.025 * turn, tilt, sy=1, pivot=(169, 405)):
        # Curls around the back of the neck.
        fill(
            "M76 354Q-59 279 19 104Q112-56 309 45Q446 73 422 181Q391 248 373 318L297 384L115 416Z",
            "101625",
        )
        face = "M73 220Q94 70 279 65Q384 72 402 216Q402 257 394 278Q429 341 399 380Q356 439 333 453Q302 472 236 455C164 443 112 404 89 339Z"
        shape(face, lg(74, 342, 399, 134, "653644", "b76349", "e58c60", "f7bd82"), "492339", 3.2)
        with clip(face):
            fill(
                "M64 260L146 113L392 129L408 200Q330 166 315 186L307 210L267 197Q202 250 156 250Q140 307 174 379L237 461L55 450Z",
                "5d2a37",
                0.56,
            )
            fill(
                "M317 159L349 187L391 185L421 263L402 343L371 358Q336 335 311 318Q332 298 308 240Z",
                "ffd181",
                0.22,
            )
            fill(
                "M371 119L431 144L429 469L294 472Q392 422 403 343L383 284Q406 201 371 119Z",
                "ffce76",
                0.67,
            )
            stroke("M396 280Q428 373 379 400", "fff6c3", 5, 0.67)
            oval(222, 346, 49, 29, "dd493f", 0.55, 16)
            oval(393, 332, 29, 24, "db5245", 0.65, 12)
            for x, y, r in [
                (232, 322, 2.4),
                (210, 341, 2.7),
                (247, 331, 1.9),
                (257, 318, 2.8),
                (231, 337, 1.4),
                (285, 324, 2),
                (385, 321, 2),
                (374, 329, 1.8),
            ]:
                oval(x, y, r, r, "813838", 0.75)
            fill("M329 286L317 331L339 344L361 332L348 316Z", "b7533c", 0.68)
            fill("M327 310Q337 301 358 327L332 332L321 326Z", "ef8b55")
            stroke("M341 313L357 324", "ffdc94", 4, 0.94)
            stroke("M322 329Q323 333 329 333M338 338L346 335", "853335", 3)
            dx, dy = look
            eye(222, 272, 1.17, 1.13, dx, dy, bl, concern, child=True, light=light)
            eye(364, 265, 0.78, 1.51, dx - 0.12, dy, bl, concern, True, True, light)
            mouth(309, 386, 1.02, op, roundness, concern * 0.6 - 0.10, True)
            glow(442, 334, 300, "ffad60", light * 0.48)
        with group(-38, 20, 1.25, sy=1.15):
            ear(False)
        # Dark, rain-matted hair.
        h = "M64 298Q-8 291-3 247Q-28 221-5 185Q-45 123 30 98Q11 56 80 43Q70 16 124 23Q121-2 179 14Q230-22 276 6Q348-6 362 55Q461 47 433 122Q472 171 404 212Q407 175 368 166Q362 183 325 192Q324 168 307 143Q290 217 185 222L214 198Q185 217 163 205L158 244Q122 263 123 310Q110 280 88 284Z"
        shape(h, lg(3, 263, 293, -11, "132538", "101823", "201824", "492932", "805036"), INK, 3)
        fill(
            "M7 208Q22 119 104 119Q132 37 259 56Q207 66 202 90Q135 94 156 141Q91 130 67 173L64 212Z",
            "344055",
            0.55,
        )
        fill("M173 166Q211 171 244 114Q328 137 317 80Q335 161 250 149Q222 189 173 166Z", "0a1725", 0.78)
        fill("M138 54Q206-3 288 27L273 21Q328 12 353 58Q310 33 263 55L230 42L147 80Z", "a56442", 0.39)
        stroke("M140 27Q180-4 202 13Q248-16 276 7Q346-5 363 53Q452 49 431 121", "feb553", 4.4, 0.78)
        stroke("M354 77Q400 63 415 92Q437 148 402 152", "fcac4e", 2.8, 0.7)
        stroke(
            "M20 146Q79 74 142 128M114 77Q159 20 208 53M194 39L239 33Q277 33 278 65", "986044", 2, 0.56
        )
        stroke("M324 130Q308 198 347 213Q303 205 308 146M182 203Q139 263 169 290", "241828", 4)
        stroke("M374 115Q415 147 389 187Q424 192 437 222", "6b3837", 4)
        if wet:
            for x, y in [
                (103, 203),
                (122, 257),
                (336, 166),
                (395, 159),
                (248, 158),
                (277, 124),
                (400, 131),
            ]:
                oval(x, y, 3.6, 4.8, "96ced9", 0.5)
                oval(x + 1, y - 3, 1.8, 2.1, "ffe7b6", 0.89)
        glow(389, 158, 166, "fdb151", light * 0.27)
