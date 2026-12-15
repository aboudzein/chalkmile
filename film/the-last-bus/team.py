"""Mark and Lea. Share the cast art with the performance in On Call."""

from math import cos, pi, sin

from dialogue import voice
from ink import (
    anim,
    bell,
    blink,
    fill,
    glow,
    group,
    lg,
    oval,
    pulse,
    radial,
    ring,
    shape,
    smooth,
    stroke,
)
from people import eye, mouth, uniform


def colleague(mark=False, live=None, speech=None):
    """Draw the still cast member or perform the night supervisor’s part."""
    if live is None:
        with group(-53 if not mark else -20, 0, 1.08, sy=1):
            uniform(True)
        portrait_head(mark)
        return
    t = live
    look = anim(
        t,
        (0.4, 0.23),
        (1.08, 0.73),
        (4, 0.59),
        (5.72, 0.84),
        (6.32, 0.44),
        (6.54, 0.7),
        (7.71, 0.84),
        (8.03, 0.21),
        (8.45, 0.14),
        (8.76, 0.79),
        (11.38, 0.74),
        (22.48, 0.22),
        (27.37, -0.25),
        (28.54, 0.82),
        (30.43, 0.73),
        (31.68, -0.32),
        (32.98, 0.83),
        (33.64, 0.68),
        (34.63, 0.88),
        (35.84, 0.77),
        (36.3, -0.35),
    )
    tilt = anim(
        t,
        (0, 3),
        (1.84, 6),
        (4, 1),
        (5.81, -4),
        (6.36, 5),
        (7.95, 2),
        (8.9, 6),
        (10.3, 2),
        (27, 7),
        (30.44, 1),
        (30.99, 3),
        (32.28, -3),
        (33.76, 1),
        (34.57, 5),
        (35.27, 2),
        (36.04, 5),
    )
    head = (
        3.4 * sin(t * 2.53)
        + 8 * bell(t, 6.05, 0.16)
        - 6 * bell(t, 8.64, 0.23)
        + 7 * bell(t, 33.89, 0.22)
        - 5 * bell(t, 35.28, 0.24)
    )
    lean = 10 * look + 21 * smooth(t, 31.82, 35.56)
    with group(9 + lean, 519 - 3 * sin(t * 1.94), 1, lean * 0.098, pivot=(9, 519)):
        with group(-20, 0, 1.08, sy=1):
            uniform(True)
        with group(186 + look * 12, 406 + head, 1, tilt, sy=1, pivot=(186, 406)):
            portrait_head(True, t, look, speech)


def portrait_head(mark, t=None, look=0, speech=None):
    # The two people who take over from Maya on the following shift.
    hair = "111d2c" if mark else "241a27"
    g = lg(
        100, 151, 355, 97, *(["56303a", "bf6a45", "eba96b"] if mark else ["381f33", "7e403d", "c5734d"])
    )
    if not mark:
        for i in range(17):
            a = pi * i / 13 - 0.55
            x, y = 168 - 247 * cos(a), 218 - 228 * sin(a)
            oval(x, y, 116, 119, radial(x - 29, y - 36, 138, "483039", "271e2c", "142035"))
    shape(
        "M56 209Q69 19 236 33Q379 30 391 151L391 230Q406 266 398 332L366 418Q328 476 262 479Q164 448 108 360Z",
        g,
        "281b24",
        4,
    )
    fill("M226 94Q132 198 174 272Q142 304 194 357L271 476Q116 417 83 294L84 154Z", "221427", 0.42)
    fill("M323 261L356 323L308 339L280 320Z", "8a3535", 0.69)
    fill("M319 230L299 315L326 320L354 310L335 298Z", "f4a062", 0.64)
    stroke("M303 329L316 334M350 316L343 320", "622136", 4)
    oval(103, 293, 36, 58, "7a3c3d")
    stroke("M87 280Q104 247 120 286L97 296L107 317", "532235", 7)
    if mark:
        fill(
            "M71 262Q-12 194 12 114Q-29 13 64 13Q84-38 201-13Q319-63 388 19Q462 53 385 171L352 110Q230 58 156 152L132 252Z",
            lg(108, -9, 94, 277, "78534b", "1b1f2b", "081725"),
        )
        fill("M46 148L44 215L77 242L96 231L115 255L137 148L103 197L106 168L83 188Z", "a39b83", 0.66)
        stroke("M71 18Q196-12 303 22M223 0Q402 5 400 111", "bc865a", 5, 0.75)
        fill(
            "M124 261Q162 317 214 332L278 378L363 373L399 314L396 413L347 475Q304 523 233 486L151 411L122 332Z",
            "18202a",
        )
        fill("M122 277L150 316L224 366L166 343L181 368L127 336Z", "53616a")
        fill("M230 371L267 346Q298 338 316 353Q352 336 382 374L335 366L315 371L289 366Z", "101725")
        if t is None:
            fill("M253 386Q307 406 361 381Q314 425 253 386Z", "d88961")
        else:
            op, roundness = voice("mark", t) if speech is None else speech
            smile = pulse(t, 0.45, 2.32, 10.72, 13.44)
            fill(
                f"M251 382Q306 364 365 378Q350 {412 + 22 * op} 303 {408 + 22 * op}Q265 408 251 382Z",
                "b4634c",
            )
            mouth(309, 384, 0.97, op, roundness, 0.4 - 1.45 * smile)
            stroke(
                "M141 121Q174 88 242 89M218 117Q290 104 345 132M243 134Q318 126 344 150",
                "662e33",
                2.6,
                0.59,
            )
            stroke("M385 171L398 301L386 401M363 445L339 472", "ffd78a", 6, 0.74)
            stroke(
                "M147 288L193 333M207 376L232 396M338 438L355 421M208 400L224 415", "7f8d93", 3, 0.73
            )
        stroke("M136 308L181 343M192 392L244 450M278 469L302 474M358 432L374 399", "79858b", 5, 0.7)
    else:
        for j in range(7):
            x = 18 + j * 61
            y = 141 - 93 * sin(j * 0.53) - max(0, j - 3) * 47
            oval(x, y, 76, 83, radial(x - 36, y - 63, 137, "82513c", "392431", "241b28", "151e2e"))
            stroke(f"M{x - 24} {y - 36}q48 -39 74 11", "bd8153", 4, 0.6)
        oval(55, 176, 89, 78, hair)
        oval(102, 325, 9, 10, "ffd576")
        ring(103, 365, 25, 39, "ffcc63", 9)
        oval(200, 291, 43, 26, "d6654c", 0.53, 17)
        fill("M243 381Q303 385 348 369Q309 445 243 381Z", "731e2a")
        fill("M251 385Q303 392 341 375Q309 412 251 385Z", "f1d5ac")
        stroke("M278 404Q303 411 318 401", "fa9174", 5)
    if t is None:
        eye(223, 247, 1.04, 0.92, 0.12, -0.12, 1, 0.07)
        eye(359, 235, 0.82, 1.05, 0.09, -0.09, 1, 0.13, True)
    else:
        down = 0.41 + 0.23 * bell(t, 6.27, 0.25) - 0.68 * bell(t, 32.05, 0.58)
        b = blink(t, 1.15, 3.19, 6.24, 8.18, 10.66, 27.96, 32.63, 34.77, 35.97)
        worry = 0.07 + 0.56 * smooth(t, 12, 24) + 0.35 * bell(t, 35.3, 0.24)
        eye(223, 245, 1.07, 0.92, look, down, b, worry, light=0.56)
        eye(359, 235, 0.82, 1.03, look, down, b, worry - 0.09, True, light=0.56)
    glow(406, 186, 249, "ffbc67", 0.24)
