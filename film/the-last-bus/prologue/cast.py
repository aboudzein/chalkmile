"""The family. Each rig faces local right. The neck is the pivot for a turn or a nod."""

from dataclasses import dataclass
from math import pi, sin
from random import Random

from ink import (
    clip,
    fill,
    glow,
    group,
    lg,
    line,
    oval,
    rect,
    ring,
    shape,
    smooth,
    stroke,
)
from lead import hair
from people import eye

EDGE = "1a1524"


@dataclass(frozen=True)
class Acting:
    # Eyes, chin, and brows move separately. The shoulders follow a turn late.
    dx: float = 0
    dy: float = 0
    lids: float = 1
    tilt: float = 0
    turn: float = 0
    smile: float = 0
    brow: float = 0
    nod: float = 0
    wet: float = 0
    lean: float = 0


def speak(x, y, w, voice, smile, child):
    op, roundness = voice
    a = op * (23 + roundness * 8)
    half = (1.0 - op * roundness * 0.32 + smile * 0.13) * w
    k = -smile * 16
    with group(x, y + op * 4, 1, -4):
        d = f"M{-half} {k} Q{-half * 0.43} {-4 - a * 0.19} -3 {-2 - a * 0.26} Q{half * 0.2} {-4 - a * 0.31} {half} {k - 1}"
        opening = (
            d + f"Q{half * 0.56} {a * 1.52 + 3} -1 {a + 3}Q{-half * 0.65} {a * 0.95 + 4} {-half} {k}Z"
        )
        oval(0, 17 + a * 0.8, half * 0.61, 5, "833045", 0.46, 4)
        if op > 0.086 or smile > 0.34:
            fill(opening, "411829")
            with clip(opening):
                if roundness < 0.8 or smile > 0.3:
                    fill(f"M-74-45H75V{-1 + smile}Q1 {8 + smile * 2} -74 -6Z", "fff0d3")
                oval(1, a * 1.06 + 3, half * 0.75, 8 + a * 0.18, "bc534e")
                stroke(opening, "661d2b", 2.8)
        stroke(d, "4a2229", 3.8 if child else 4.8)
        stroke(f"M-16 {a + 8} Q-5 {a + 13} 12 {a + 9}", "ffdeb6", 2.6, 0.86)
        if not child or smile > 0.19:
            stroke(f"M{-half - 1} {k - 4}l-5 9", "843d36", 2.9, 0.7)


def young_glasses(t, turn, blue):
    # These are the round frames from the first prescription. One arm is taped.
    left = "M149 236C148 197 178 181 225 184C270 184 295 207 293 242C293 288 261 314 220 312C181 310 152 281 149 236Z"
    right = "M313 228C312 197 339 180 365 179C402 178 418 199 417 234C417 270 396 295 365 294C337 294 316 270 313 228Z"
    stroke("M64 249L155 221M291 229Q301 211 315 223", "321e26", 11)
    stroke("M66 245L151 219M291 225Q301 207 315 219", "e9b276", 2.4, 0.98)
    with group(113, 232, 1, -17):
        rect(-15, -7, 29, 17, "e3be8a", r=3)
        line(-9, -7, -8, 9, "a58463", 1.6)
        line(0, -7, 1, 9, "a58463", 1.6)
        line(7, -7, 8, 9, "a58463", 1.6)
    for path, x in ((left, 214), (right, 364)):
        with group(1, 6):
            stroke(path, "652735", 7, 0.47)
        fill(path, lg(198, 184, 218, 313, "35365b49", "b9d6ec0c", "c9efff3b"))
        with clip(path), group(x + 15 * sin(1.4 * t) - 27 * turn, 239, 1, -27):
            rect(-66, -108, 25, 240, "fff7df", 0.13)
            rect(-33, -108, 7, 240, "fff", 0.07)
            rect(21, -108, 8, 240, "a5ecff", 0.1 * blue)
            line(-26, 33, 34, 32, "aae1ff", 2, 0.32 * blue)
            line(-44, 39, 25, 39, "aae1ff", 2, 0.29 * blue)
        stroke(path, "1f1929", 10)
        stroke(path, lg(x, 174, x + 13, 319, "e9ae67", "613938", "3e2332", "ae6c4b"), 5.5)
        oval(x - 43, 195, 6, 2, "fff2c7", 0.9)
    stroke("M162 200Q197 171 252 188M334 187Q366 169 395 187", "ffe5b8", 3.4, 0.88)
    stroke("M167 285Q202 324 253 306M365 294L389 288", "f3cb89", 2.8, 0.95)
    rect(139, 212, 17, 16, "562934", r=4)
    oval(146, 220, 3, 2, "fff2b4")
    glow(391, 186, 47, "ffbd69", 0.33 + 0.2 * sin(t * 2))


def young_head(t, p, voice, blue):
    op, _ = voice
    turn = p.turn
    h = 16 * turn
    jaw = op * 8
    contour = f"M71 255Q46 118 164 35Q326-24 391 100Q400 140 394 203L405 272Q418 340 380 {381 + jaw}Q346 {418 + jaw} 306 {434 + jaw}Q281 {445 + jaw} 239 {432 + jaw}Q185 417 130 357L87 319Z"
    shape(contour, lg(43, 304, 373, 133, "864654", "bc6762", "ef9974", "ffcc9d", "ffe4ba"), EDGE, 4)
    with clip(contour):
        fill(
            "M-27 71L298 28L418 111L442 196L362 115Q340 164 301 146Q258 179 211 158L181 198L156 225L141 286L151 363L246 443L153 456L-33 330Z",
            "733344",
            0.58,
        )
        fill("M261 165Q319 165 344 119L381 157L374 225L296 262L266 227Z", "fff0c5", 0.41)
        fill("M163 304Q201 281 265 289Q290 320 240 343L171 354Z", "ee7968", 0.42)
        oval(226, 314, 70, 29, "e2655d", 0.34, 15)
        oval(388, 292, 37, 26, "e4554b", 0.41, 11)
        with group(h, 3 * p.smile):
            shape(
                "M314 224L315 274L303 306L315 319L345 309L348 294L332 277L331 225Z",
                lg(298, 270, 347, 265, "d18a6b", "b35851", "ebb48b"),
                w=0,
            )
            fill("M325 254L330 272L349 295L341 305L320 302Z", "ffdab0")
            stroke("M323 312L314 309M344 306L350 297L338 282", "ae5b49", 3)
            stroke("M349 295L339 281", "ffedc2", 4.1)
            wide = 0.88 - 0.19 * p.smile + 0.10 * p.brow
            for far, x, y, k in [(False, 222, 240, 1.16), (True, 367 - 9 * turn, 232, 0.88)]:
                eye(
                    x,
                    y,
                    k,
                    wide,
                    p.dx,
                    p.dy,
                    p.lids,
                    p.brow - 0.19 - p.smile * 0.24,
                    far,
                    True,
                    0.42 + 0.36 * blue,
                    True,
                )
                if p.wet:
                    with group(x, y, k, -3 if not far else -6):
                        d = "M-36 3Q-2 17 36 5"
                        stroke(d, "b6e4ef", 4, p.wet * 0.78 * p.lids)
                        stroke("M-28 8L-14 11M9 11L16 10", "fff6e2", 2.5, p.wet * p.lids)
            for x, y, r in [
                (192, 305, 2.3),
                (207, 310, 2.9),
                (223, 324, 2.4),
                (237, 297, 2.4),
                (243, 317, 2.8),
                (254, 289, 2.7),
                (264, 307, 2.7),
                (281, 302, 2.6),
                (289, 288, 2.2),
                (379, 298, 2.5),
                (387, 292, 2.1),
            ]:
                oval(x, y, r, r * 0.86, "a14638", 0.65)
            speak(301, 355, 36, voice, p.smile, True)
        fill(
            "M15 38L424 48L363 124L245 167L160 226L204 271L151 346L192 402L329 450H94Z",
            lg(95, 224, 284, 292, "1b2345", "34213d", "5e3040"),
            0.33,
        )
        stroke(
            f"M387 100Q401 146 394 201L405 269Q421 344 370 {390 + jaw}L345 {413 + jaw}",
            "ffdda2",
            8,
            0.85,
        )
        stroke("M393 155L394 209L405 271L406 306", "b6f6ff", 6, blue * 0.82)
        if p.wet > 0.70:
            # A tear collects under the near lens, then tracks the cheek.
            u = smooth(p.wet, 0.70, 0.995)
            x = 186 + h - 2 * sin(pi * u)
            y = 250 + 103 * u
            stroke(f"M{186 + h} 252Q{181 + h} {245 + 45 * u} {x} {y}", "a4d4ea", 5, 0.27 * u)
            oval(x, y, 4 + u, 5 + u * 3, "bcdbdf", 0.68)
            oval(x - 1.7, y + 2, 1.9, 2.6, "fff0d9")
    with group(-5, 9, 1.015, 1.1 + 1.2 * sin(t * 1.71), pivot=(0, 0)):
        hair(t + 46, turn * 3.3)
    shape(
        "M128 275Q102 217 66 241Q42 260 65 303Q84 339 126 327L146 309Z",
        lg(56, 265, 136, 317, "f8b07f", "cc6b58", "894347"),
        "61313c",
        3.8,
    )
    stroke("M64 279Q52 241 85 252Q116 263 116 302L88 286", "9b4543", 5)
    stroke("M61 261Q66 230 100 242M81 316Q96 330 109 326", "ffcd87", 4.8)
    with group(h, 0):
        young_glasses(t, turn, blue)
    glow(391, 219, 160, "7ddaff", 0.27 * blue)
    glow(43, 95, 194, "ff9c4f", 0.18)


def bow_tie(t):
    with group(262, 502 + 1.5 * sin(t * 2.4), 0.92, -6):
        for side in (1, -1):
            with group(0, 0, side, 1.6 * side, sy=1):
                shape(
                    "M-4-18Q46-54 64-44Q78-4 69 33Q48 41-5 15Z",
                    lg(44, -39, 31, 30, "b24941", "852335", "4d152c"),
                    "37142a",
                    3.4,
                )
                fill("M4 6L61 18L58-14Z", "4a1127", 0.8)
                fill("M12-6L62-35L64-21Z", "f57d52", 0.38)
                stroke("M24-22L60-42L67-39", "ffb576", 2, 0.78)
                stroke("M22 1L51 6", "cb5041", 2.7)
        rect(-17, -23, 40, 43, "4b1626", r=10)
        rect(-15, -21, 34, 37, lg(-9, -25, 12, 19, "f19a54", "bc4240", "741635"), r=9)


def boy_body(t, dress):
    # Room for the neck behind both collars.
    shape(
        "M124 331L247 342L274 479L242 541L93 484Q145 437 124 331Z",
        lg(120, 422, 251, 452, "7e3841", "d17858", "f6b27b"),
        EDGE,
        3,
    )
    fill("M129 315L284 376L256 449L219 467L133 443Z", "542438", 0.53)
    body = "M103 413Q50 429-13 476Q-63 509-80 609L-109 899L-44 986L-11 931L15 1172L440 1174L418 959L474 914Q475 664 427 538Q390 462 261 430L246 480Q152 486 103 413Z"
    if not dress:
        shape(body, lg(-35, 526, 472, 665, "533440", "8e3c35", "c96337", "eaa452", "f3c580"), EDGE, 5)
        with clip(body):
            for i in range(10):
                v = 536 + i * 66
                d = f"M-144 {v - 56}Q267 {v + 82} 520 {v - 45}"
                stroke(d, "613343", 23, 0.79)
                stroke(f"M-144 {v - 39}Q267 {v + 99} 520 {v - 28}", "fbc785", 5, 0.75)
            fill("M-56 538Q63 601 59 747L137 847L151 977L146 1134L-184 1129Z", "301f36", 0.43)
            fill(
                "M77 550L144 684L195 736L128 721L117 781L224 911L109 907L187 1024L50 970Z",
                "56283c",
                0.59,
            )
            stroke("M124 749Q103 539-22 518", "722c36", 5)
            stroke("M418 578L379 622L320 653M401 715L425 660", "ffd48d", 4, 0.5)
        collar = "M99 397Q152 453 228 456L260 430L285 449Q306 496 251 511Q176 523 74 434Z"
        shape(collar, lg(93, 435, 278, 449, "4a2c3a", "853839", "a14931"), "582537", 3)
        for j in range(22):
            u = j / 22
            x = 94 + 160 * u
            y = 409 + 97 * u - 45 * u * u
            line(x, y, x - 18 + 19 * u, y + 28 + 18 * u, "ffd196", 2.4, 0.53)
        stroke("M-72 554Q-61 491 28 451L93 418", "fac073", 5.3, 0.7)
        return
    shape(body, lg(-55, 498, 430, 801, "436184", "243755", "16223d", "0b152e"), "130f21", 5)
    with clip(body):
        fill("M-37 470Q106 531 70 695L22 872L171 1021L112 1133L-118 1119Z", "0b182c", 0.64)
        fill("M306 425L416 608L396 740L332 786L441 763L387 862L498 802L484 432Z", "5e7793", 0.43)
        stroke("M-42 474Q142 483 95 760L84 776", "08182e", 6)
        stroke("M88 712L-17 770L81 744M405 864L369 897L451 852", "56759a", 4, 0.73)
        stroke("M106 435L40 465Q-55 515-56 631", "ffc781", 6, 0.82)
    shape(
        "M108 410L232 467L260 432L326 513L298 784Z",
        lg(108, 472, 345, 570, "7a7991", "efd1ab", "ffe5be"),
        "292137",
        3,
    )
    for k in [0, 1, 2]:
        oval(275 + k * 10, 564 + 65 * k, 5.5, 6.5, "906353")
        oval(277 + k * 10, 562 + 65 * k, 4, 4, "ffeed4")
    shape(
        "M105 410L90 464L218 567L248 481L155 437Z",
        lg(102, 401, 184, 564, "a49294", "ffdfb7", "fff0d6"),
        "754452",
        2,
    )
    shape("M260 424L256 481L314 538L304 467Z", "f7d9b3", "815258", 2)
    shape(
        "M278 439L383 509L363 539L388 550L297 784L327 540Z",
        lg(332, 488, 384, 676, "7792a8", "273e5d", "182845"),
        "142239",
        3,
    )
    shape(
        "M102 407L16 473L91 526L67 548L298 786L181 510Z",
        lg(45, 438, 280, 757, "54728c", "304961", "162239"),
        "101f36",
        3,
    )
    stroke("M20 471L94 525L69 549L281 762M304 760L387 548", "96bbca", 2.8, 0.74)
    stroke("M322 612L390 599", "0b162b", 12)
    stroke("M323 613L391 600", "688298", 3)
    stroke("M297 778L285 1063", "050f22", 5)
    for y in [814, 949]:
        oval(309, y, 14, 13, "091224")
        ring(309, y, 11, 10, "bf9465", 2.2)
    bow_tie(t)


def boy(t, pose, voice=(0, 0.25), dress=False, blue=0.15):
    p = pose
    lift = 3.4 * sin(t * 2.39) + 1.1 * sin(t * 5.15)
    with group(124 + p.lean, 456 + lift, 1, p.lean * 0.046, pivot=(124, 456)):
        boy_body(t, dress)
        with group(
            155 + p.turn * 20,
            385 + p.nod + 2 * voice[0] + 2 * sin(2 * t),
            1 + 0.042 * p.turn,
            p.tilt,
            sy=1,
            pivot=(155, 385),
        ):
            young_head(t, p, voice, blue)
        glow(118, 528, 231, "ef8950", 0.11)


def dad_hair(t):
    mass = "M129 286Q101 258 78 266Q47 257 48 234Q18 214 33 176Q-6 164 5 114Q13 133 22 128Q-8 73 59 42Q48-10 123-6Q147-33 215-19Q278-52 332-21Q383-52 404-24Q438-20 424 12Q441 57 385 70Q384 120 349 136L338 84Q306 112 264 99Q205 78 174 125Q195 136 165 178L149 191L147 267Z"
    shape(mass, lg(75, -28, 248, 225, "bc9480", "70433e", "4b3034", "2c2331", "322239"), EDGE, 4.6)
    with clip(mass):
        fill(
            "M45 87Q102 39 128 71C193 25 252 66 276 0Q271 32 221 53Q309 39 370-19L340-54L67-12Z",
            "c3997b",
            0.6,
        )
        fill(
            "M-12 95Q34 174 91 131Q132 146 158 126Q179 193 141 260L89 282L54 226L79 220Z",
            lg(12, 118, 131, 277, "b5ae9b", "75696d", "706471"),
            0.91,
        )
        fill("M-2 109Q92 192 168 131Q121 178 39 160L84 204L41 174Z", "cec0aa", 0.7)
        for i in range(10):
            stroke(
                f"M{43 + i * 5} {139 + i * 8} Q{64 + i * 6} {169 + i * 6} {150 - 1.1 * i} {142 + i * 12}",
                "f6d5a2" if i % 3 else "301e31",
                2.6,
                0.51,
            )
        for k in range(9):
            stroke(
                f"M{51 + k * 7} {74 + k * 3} Q{67 + k * 11} {6 + k} {194 + k * 8} {16 + 6 * k} Q{352 + k * 4} {36 + k * 7} {399 + k * 3} {-27 + k * 6}",
                "f1ac71" if k % 3 else "533345",
                2.8,
                0.57,
            )
        fill("M127 104Q216 65 244 86Q293 111 340 64L304 94L344 86L336 151L128 158Z", "1f192b", 0.61)
    stroke(
        "M10 103Q20 51 60 47Q58 0 121-1Q158-31 202-16M239-23Q280-42 330-19L354-29Q382-43 404-25",
        "ffcf92",
        6,
        0.92,
    )
    stroke("M82 28Q104-20 178-24M240 56Q371 103 413 62M361 77Q354 136 307 138", "342032", 4.3)
    stroke("M369 70Q383 117 341 134M369-5Q416 6 434-17", "eebe87", 3, 0.91)
    with group(295, 72, 1, 0.8 * sin(2.3 * t)):
        fill("M0-8Q-27 46-103 40Q-46 42-47 15L-16-9Z", "503234")
        stroke("M-104 40Q-38 47-11 5", "774338", 3)


def dad_head(t, p, voice, blue):
    jaw = voice[0] * 8
    h = 20 * p.turn
    contour = f"M66 265Q24 54 187 30Q318-41 385 92Q399 134 391 203L411 247L399 300Q419 347 378 {436 + jaw}L357 {478 + jaw}Q342 {503 + jaw} 293 {505 + jaw}Q227 {498 + jaw} 132 {402 + jaw}L89 341Z"
    shape(contour, lg(93, 297, 375, 107, "98505a", "cb7760", "efaf83", "f0c895"), EDGE, 4.5)
    with clip(contour):
        fill(
            "M132 266L180 244L163 209L200 181L324 165L381 198L434 124L334 8L67 69L41 323Z",
            "8e3d44",
            0.5,
        )
        fill("M171 190L162 131Q222 92 280 106L360 89L381 169L301 183L276 224Z", "ffdfac", 0.51)
        fill("M181 244L264 236L283 283L226 361L156 298Z", "ffc186", 0.64)
        fill("M181 283L221 308L261 304L268 323L208 354L182 327Z", "d3755e", 0.56)
        oval(219, 297, 68, 26, "b3373d", 0.23, 14)
        oval(383, 274, 37, 24, "b53541", 0.44, 13)
        # Cheeks and the clipped beard move with the jaw.
        beard = (
            "M99 235L141 254L158 295L225 354L265 366L337 368L405 295L422 486L329 560L157 495L90 409Z"
        )
        with group(0, jaw):
            shape(beard, lg(98, 272, 386, 436, "5f4140", "6c4f49", "664034", "774e3f", "987256"), w=0)
            with clip(beard):
                fill(
                    "M107 261L175 354L242 395L260 452L309 461L356 416L407 365L376 527L212 508L51 379Z",
                    "352533",
                    0.7,
                )
                fill(
                    "M150 308L168 347L147 333L179 374L224 408L230 433L192 418L231 477L101 394L102 259Z",
                    "d3c2a4",
                    0.7,
                )
                fill("M243 465Q295 481 336 459L310 488L343 472L355 507L282 521Z", "b6a793", 0.75)
                fill("M161 298L206 343L189 342L201 361L173 343L161 323L139 310L126 263Z", "92817a", 0.8)
                rng = Random(111)
                for _ in range(226):
                    x, y = rng.uniform(126, 402), rng.uniform(273, 507)
                    if 227 < x < 369 and 342 < y < 427:
                        continue
                    line(
                        x,
                        y,
                        x + (286 - x) * 0.04,
                        y + rng.uniform(4, 13),
                        rng.choice(["1c192b", "392133", "fbce93"]),
                        rng.uniform(1.4, 3.4),
                        0.36,
                    )
            stroke("M326 483Q346 469 362 441M171 357L185 377M200 385L207 403", "ffdaa0", 3, 0.77)
        with group(h, p.smile * 4):
            # Inherited eyes, heavier eyelids and the tiny creases on the outside.
            for far, x, y, k in [(False, 218, 231, 1.04), (True, 354 - p.turn * 7, 221, 0.85)]:
                eye(
                    x,
                    y,
                    k,
                    0.73 + 0.16 * p.brow - 0.15 * p.smile,
                    p.dx,
                    p.dy,
                    p.lids,
                    p.brow - 0.24,
                    far,
                    False,
                    0.57,
                    True,
                )
                with group(x, y, k, 0, sy=k):
                    stroke("M-32 26Q0 41 30 22", "8c4139", 3.4, 0.85)
                    stroke("M-27 33Q-8 39 22 30", "ffe0a6", 2.5, 0.71)
                    if p.wet:
                        stroke("M-32 8Q-12 19 23 9", "fff3ca", 2.5, p.wet)
                with group(x, y, k if not far else -k, -2 if far else 0, sy=k):
                    stroke("M-45 3L-63 7M-40 11L-55 20M-47-6L-59-9", "873e3c", 2.5, 0.87)
                    stroke("M-44 15L-58 23", "ffd095", 2, 0.83)
                    stroke(
                        f"M-52 {-45 + 10 * p.brow}Q-27 {-67 + 4 * p.brow} 29 {-51 - 10 * p.brow}",
                        "4b302d",
                        8.7,
                    )
                    stroke(
                        f"M-46 {-50 + 10 * p.brow}Q-19 {-64 + 5 * p.brow} -6 -58", "c09065", 3.5, 0.75
                    )
            for i in range(3):
                stroke(
                    f"M{210 + i * 21} {136 + i * 12} Q270 {115 + i * 14} {339 - i * 13} {133 + i * 12}",
                    "a35a49",
                    2.4,
                    0.57,
                )
            stroke("M267 176L279 193L278 206M310 168L300 187", "90453f", 2.6, 0.73)
            fill(
                "M291 197L276 271L265 299Q261 322 285 325L324 332L357 310L321 254L314 205Z",
                "9a5046",
                0.93,
            )
            fill(
                "M303 192L322 200Q319 239 360 294Q369 307 347 313L314 317L276 302L303 282Z",
                lg(281, 266, 352, 242, "c17258", "ffca93", "ffd9a3"),
            )
            oval(331, 301, 23, 12, "c95a46", 0.51, 7)
            stroke("M297 315Q282 306 277 313M330 320L348 313", "763433", 4.3)
            stroke("M331 246L353 283L362 296", "ffe0ad", 4.6, 0.92)
            stroke("M266 306Q241 317 232 347M360 302L382 338", "92443a", 3.4)
            stroke("M261 322L247 342", "ffbd85", 3.2)
            fill("M252 355Q300 344 369 353L364 385L346 406L257 397L239 372Z", "bb7153")
            speak(303, 371, 52, voice, p.smile, False)
            # A very slightly lopsided moustache.
            shape(
                "M309 334Q288 317 258 332L219 367L214 378L250 366L237 379L276 359L269 364L309 352L349 355L380 371L372 355L389 364Q355 308 309 334Z",
                lg(265, 311, 273, 373, "926247", "5b392f", "3d2631"),
                "583336",
                2,
            )
            stroke(
                "M258 335L230 361M296 334L261 354M353 334L372 351M316 338L342 342", "d09c71", 2.4, 0.77
            )
        fill("M111 60L216 104L195 170L158 201L201 268L162 287L244 418L261 514L39 434Z", "1f284a", 0.34)
        stroke("M377 70Q398 129 392 201L411 246L401 300Q421 375 361 466", "ffde9f", 9, 0.92)
        stroke("M379 71L395 164L392 207L411 250M405 317L404 349L389 411", "aae8ff", 7, blue * 0.94)
    dad_hair(t)
    shape(
        "M131 272Q98 212 66 251Q43 286 80 329Q89 348 117 337L138 305Z",
        lg(65, 231, 130, 312, "f0976d", "ce6955", "8c4144"),
        "623037",
        3.3,
    )
    stroke("M76 293Q57 248 87 252Q120 261 115 311L88 288M87 279L95 274", "843837", 6)
    stroke("M60 267Q66 224 102 244M78 324Q95 345 109 332", "ffcb8a", 5)
    glow(365, 201, 170, "85e5fa", blue * 0.21)


def flannel(x, y, w, h):
    rect(x, y, w, h, lg(27, 446, 426, 840, "9a5d46", "854235", "462235"))
    for j in range(10):
        for k, c, v in [(0, "352334", 33), (25, "e6ac71", 2.5), (32, "51202c", 4)]:
            a = j * 80 + k
            line(x + a, y, x + a + 24, y + h, c, v, 0.52)
            line(x, y + a, x + w, y + a - 16, c, v, 0.53)


def dad_body(t, coat):
    shape("M117 323Q139 418 73 441L277 617L333 500Q273 467 279 391Z", "9f544c", EDGE, 4)
    torso = "M77 399Q-135 431-186 544L-227 812L-219 944L-145 951L-132 1162L535 1169L502 969L602 941L556 622Q533 484 375 451L283 422L274 529L167 491Z"
    with clip(torso):
        flannel(-240, 363, 885, 830)
        fill("M-103 453Q81 453 82 709L163 909L17 1196H-255V393Z", "151934", 0.4)
        fill("M35 875L90 745L68 547L237 883L71 818Z", "3b1d30", 0.77)
        line(306, 508, 265, 1131, "411e2d", 31, 0.72)
        line(306, 508, 265, 1131, "ffc57b", 2.4, 0.76)
        for y in range(605, 1140, 101):
            x = 306 - (y - 508) * 0.07
            oval(x, y, 10, 11, "281524")
            oval(x, y - 2, 8, 8, "e3b57d")
            line(x - 3, y - 2, x + 2, y, "8f583c", 2)
        stroke("M-190 547Q-48 405 45 591L81 742L35 923", "271932", 5)
        shape("M67 424L259 545L278 652L95 520L18 530Z", "844439", "331829", 3.5)
        shape("M314 459L341 522L337 606L411 467Z", "be6844", "47212b", 4)
        stroke("M376 693L501 675L491 804L392 840L372 798Z", "dc8b65", 3, 0.8)
        stroke("M367 690L436 723L501 673", "331c33", 5)
        # A brass pencil clipped into his shirt pocket.
        with group(468, 672, 1, 7):
            rect(-8, -52, 19, 80, "2c2330", r=3)
            rect(-6, -59, 16, 24, "eaab58", r=6)
            rect(-4, -50, 6, 56, "ffdf90", r=3)
        if coat:
            shape(
                "M-288 400L104 381Q135 587 277 678L221 1200L-294 1189Z",
                lg(-151, 411, 240, 814, "789186", "394957", "152334", "132235"),
                EDGE,
                5,
            )
            shape(
                "M616 389L385 410Q407 594 335 660L306 1209H659Z",
                lg(355, 601, 613, 607, "516667", "3a4d56", "152235"),
                EDGE,
                4,
            )
            stroke("M-170 520Q83 431 47 813L18 859", "091723", 6)
            stroke(
                "M-180 548Q-54 415 15 574L36 630M-125 810L34 755M-68 748L-117 793", "9eb2a0", 4, 0.57
            )
            fill("M32 540L179 666L151 692L212 821L134 752L58 560Z", "141d2d")
            stroke("M272 680L240 1168M337 674L317 1172", "0e1724", 16)
            for j in range(38):
                line(269 - j * 0.9, 706 + j * 12, 280 - j * 0.9, 706 + j * 12, "bcc3ae", 4, 0.72)
            line(425, 744, 512, 701, "141f30", 18)
            for x, y in [(134, 612), (394, 628), (201, 780)]:
                oval(x, y, 11, 10, "253043")
                ring(x, y, 10, 10, "a79470", 3.7)
    stroke(torso, EDGE, 6)
    stroke("M-173 509Q-74 431 80 400M375 453L478 486L534 552", "ffc589", 7, 0.79)
    if not coat:
        return
    # The same rust scarf is visible in the audience in spring.
    shape(
        "M26 379L147 375Q242 496 352 440L444 476L410 561L263 635Q51 582-36 487Z",
        lg(43, 403, 388, 582, "f29152", "b74532", "632038", "8c272b"),
        "351724",
        6,
    )
    shape(
        "M56 427Q113 531 403 508Q425 534 384 565L273 631Q106 591-12 480Z",
        lg(119, 411, 268, 629, "f9a365", "b13b2c", "772130"),
        "662032",
        3.3,
    )
    fill("M78 470Q177 541 385 513L295 544L364 533L320 569L278 574Z", "63192b", 0.81)
    for i in range(20):
        x = 42 + 14 * i
        y = 478 + 141 * (i / 20) - 52 * (i / 20) ** 2
        line(x, y, x - 12, y + 31, "ffd08e", 2, 0.42)
    with group(325, 547, 1, -6 + sin(t * 1.58) * 2):
        shape(
            "M-36 12L53-21L32 142L51 285L-47 306L-52 130Z",
            lg(-32, 14, 43, 279, "5c192c", "922333", "de5b39"),
            "35192b",
            4,
        )
        for y in (221, 237, 256):
            line(-45, y + 22, 40, y, "e6ab69", 5, 0.87)
        for j in range(12):
            line(-43 + 8 * j, 300 - 1.9 * j, -47 + 8 * j, 328 + 6 * sin(j) - 1.9 * j, "b13e31", 5)


def dad(t, pose, voice=(0, 0.3), coat=False, blue=0.0):
    p = pose
    with group(156 + p.lean, 454 + 3.6 * sin(1.91 * t), 1, p.lean * 0.044, pivot=(156, 454)):
        dad_body(t, coat)
        with group(
            164 + 18 * p.turn,
            404 + p.nod + 4 * voice[0] + 1.8 * sin(t * 3),
            1 + 0.035 * p.turn,
            p.tilt,
            sy=1,
            pivot=(164, 404),
        ):
            dad_head(t, p, voice, blue)
        if coat:
            rng = Random(38)
            for i in range(38):
                u = rng.uniform(0, 1)
                x = -172 + 183 * u
                y = 515 - 122 * u + 15 * sin(u * pi * 1.45) + rng.uniform(17, 44)
                oval(x, y, rng.uniform(2, 8), rng.uniform(1, 4), "f7f1df", 0.65)
