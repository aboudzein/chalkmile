"""Evan, the playable engineer. Local time in this rig is measured from On Call."""

from math import pi, sin
from random import Random

from dialogue import voice
from ink import (
    anim,
    bell,
    blink,
    bound,
    clip,
    fill,
    glow,
    group,
    lg,
    line,
    oval,
    pulse,
    rect,
    ring,
    shape,
    smooth,
    stroke,
    text,
)
from people import eye

INK = "151828"
EARBUD = (113, 284)


def cord(t, x, y, long, drag):
    # Each end lags his shoulders by a few frames. Shorter drawstring on his right.
    sway = (
        2.4 * sin(2.2 * t + drag)
        - 8 * bell(t, 4.49 + 0.09 * drag, 0.26)
        + 5.2 * bell(t, 12.47, 0.33)
        - 5.8 * bell(t, 27.44, 0.33)
    )
    with group(x, y, 1, -3 + drag):
        oval(0, 0, 13, 15, "0e1826")
        ring(0, 0, 11, 12, "839795", 3, 0.9)
        oval(-6, -8, 3, 2, "d8c297")
        d = f"M0 0C-12 46 {sway + 17} 91 {sway + 5} {long}"
        with group(-6, 7):
            stroke(d, "040d19", 15, 0.74, 3)
        stroke(d, "101722", 14)
        stroke(d, "a2a59a", 10)
        stroke(d, "e6d3a5", 4, 0.8)
        with group(sway + 5, long, 1, 5 - sway * 0.31):
            rect(-6, -9, 12, 28, "132330", r=4)
            line(-4, -6, 4, -6, "e59850", 4)
            line(-4, 0, -4, 15, "738486", 2)
            line(-3, 19, -5, 25, "c9b289", 2, 0.87)
            line(2, 18, 3, 23, "ccc1a0", 2, 0.84)


def hoodie(t):
    # Loose shoulders, brushed seams and scrunched cotton at the neck.
    cloth = lg(-201, 486, 558, 813, "4b6872", "233a4b", "0b192a", "1e3342", "344c59")
    body = "M-89 473Q-166 490-215 566Q-236 598-259 642L-272 687Q-299 726-284 771Q-323 857-321 1022H687Q664 864 651 809Q661 761 632 708Q624 659 593 613Q547 527 456 499L338 428L17 420Z"
    shape(body, cloth, "06131e", 6)
    with clip(body):
        fill(
            "M-262 618Q-216 532-82 532L93 708L26 737L76 826L45 824L71 1037H-334L-271 887L-191 749L-258 803Z",
            lg(-235, 556, -107, 878, "345563", "172a3e", "0c1729", "162835"),
        )
        fill("M-296 826Q-244 773-135 718L-181 783L-71 740L-222 847L-161 825L-319 963Z", "0a172b", 0.81)
        fill("M-75 605Q-5 646-42 715L-46 679L-155 708L-105 665L-196 664Z", "4c6a74", 0.31)
        fill("M-294 695Q-253 509-128 513Q-204 545-231 658L-191 633Z", "7ca1a7", 0.45)
        fill("M133 829Q57 760 65 696L121 748L102 687L167 774L171 811L128 791Z", "446576", 0.52)
        fill("M437 551Q550 625 520 819L582 766L623 830L598 739L619 717L550 579Z", "536674", 0.42)
        fill("M565 622L528 713L536 662L468 847L582 719L553 733Z", "0e1f30", 0.83)
        stroke("M-207 581Q-106 526-48 628Q-10 706-18 771M516 573Q473 625 466 718", "081527", 6, 0.9)
        stroke("M-195 581Q-115 546-62 628L-43 684M524 576Q496 601 484 636", "819198", 2.3, 0.65)
        stroke("M-287 776Q-296 733-258 690L-248 648Q-201 508-110 503", "75b5c5", 10, 0.59)
        stroke("M497 526Q568 555 606 656M622 681L629 713L650 786", "fec77b", 10, 0.9)
    # A sun-faded brick red T-shirt peeks through the open zip.
    shirt = "M42 481L148 421L328 442Q411 504 427 714L402 964L303 984L130 692Z"
    shape(shirt, lg(161, 528, 401, 725, "4d2531", "995042", "b85c40", "834033", "402632"), "161624", 4)
    with clip(shirt):
        fill("M161 538Q231 646 394 593L315 659L284 657L312 731L185 638Z", "f6a464", 0.24)
        fill("M401 603L325 706L379 678L331 725L363 846L372 755L426 682Z", "5c2931", 0.88)
        fill("M198 778L357 829L406 796L391 842L356 858L299 846Z", "f0c483", 0.35)
        rng = Random(391)
        for _ in range(145):
            x, y = rng.uniform(151, 425), rng.uniform(510, 867)
            line(x, y, x + rng.random() * 6, y - 0.56, "ffe1a2", 1.4, 0.18)
    # The shirt collar follows the neck rather than the folds of the hood.
    neck = "M108 304Q153 423 104 463Q225 623 307 555Q346 532 346 495L298 439L310 334Z"
    shape(neck, lg(143, 398, 326, 515, "593142", "b06961", "e9a480"), "351e30", 4)
    fill("M127 363L321 458L336 510L277 546L223 518Q158 501 113 451Z", "4b273b", 0.8)
    stroke("M100 438Q183 558 270 573Q334 571 351 486", "42212c", 32)
    stroke("M101 446Q183 573 274 574Q330 574 356 492", "7a3936", 24)
    stroke("M110 469Q173 567 268 584Q328 593 357 509", "eba268", 3, 0.77)
    stroke("M150 492Q218 562 281 563Q327 560 341 515", "e07b51", 4, 0.4)
    # Far side of the lowered hood catches the lamp.
    shape(
        "M315 431Q363 376 417 429L494 489Q527 530 506 556L459 593Q450 706 433 766L386 1004L368 974Q429 646 342 513Z",
        lg(343, 575, 496, 506, "0a1623", "233245", "475663", "917455"),
        "0a1222",
        5,
    )
    fill("M355 499Q445 490 494 524L471 535L418 524L371 537Z", "121f33", 0.86)
    stroke("M385 494Q451 520 472 577Q472 593 455 613M424 610L414 725", "65767a", 4, 0.62)
    stroke("M373 408Q423 413 494 495Q516 513 510 546L490 568", "ffc97e", 6, 0.93)
    # The near side is doubled over and slightly stretched from wear.
    hood = "M108 360Q77 314 25 318Q-19 309-56 355Q-109 358-141 430Q-186 502-126 539Q-59 575-35 617Q48 675 160 690L239 795L338 990L369 954Q313 682 211 558Q165 494 121 472Q90 431 108 360Z"
    shape(hood, lg(-135, 417, 248, 782, "567680", "304f5d", "182c3d", "132537", "1f3441"), "081426", 6)
    with clip(hood):
        fill(
            "M108 334Q39 313-39 423Q52 363 70 406Q40 457 100 499L215 579L248 648L199 522L124 420Z",
            lg(-22, 394, 157, 516, "0d182c", "091524", "142839"),
        )
        fill("M-136 431Q-37 357 86 367L21 333L-71 362Z", "6a9096", 0.63)
        fill(
            "M-153 449Q-46 400 25 402L-101 462Q-88 487 17 513Q139 547 181 617L112 587Q81 538-58 519L-205 491Z",
            "50727a",
            0.51,
        )
        fill(
            "M-128 508Q-31 548 37 551Q114 565 178 648Q104 577 7 601L75 616Q1 618-42 591Z",
            "071828",
            0.73,
        )
        fill("M-56 611Q79 666 137 633L184 686L121 672Z", "617f86", 0.43)
        stroke("M-106 537Q-7 562 60 571Q150 585 173 648", "74959b", 3, 0.48)
        stroke("M-138 423Q-123 367-54 356Q-8 284 92 333M-165 492L-133 525", "92c5c1", 11, 0.78)
        stroke("M-108 459Q-55 427-24 423M-26 601Q62 652 141 643", "8aadab", 3, 0.54)
    # Parallel tape and separate teeth on the two sides of a faded zipper.
    for path in ("M127 479Q266 590 342 929", "M349 490Q429 597 392 884"):
        stroke(path, "061421", 14)
        stroke(path, "44606b", 7)
        stroke(path, "90988a", 2, 0.82)
    for j in range(33):
        v = j / 33
        x, y = 127 + 278 * v - 63 * v * v, 479 + 222 * v + 228 * v * v
        line(x - 4, y + 2, x + 4, y - 2, "a1aaa8", 3.3, 0.71)
        x, y = 349 + 160 * v - 117 * v * v, 490 + 214 * v + 180 * v * v
        line(x - 4, y, x + 4, y, "958f83", 3.2, 0.76)
    cord(t, 426, 575, 164, 2)
    cord(t, 159, 611, 202, -1)
    # Three uneven stitches where the shoulder seam has frayed.
    stroke("M-115 587L-104 576M-101 592L-90 581M-90 599L-81 586", "c8965e", 3.7, 0.86)
    glow(498, 526, 196, "e89b51", 0.14)


def lip(op, roundness, smile):
    # Corners move independently of the jaw. The lips part on vowels, narrow
    # on rounded sounds and stay closed on the quiet reaction shots.
    w = 51 + smile * 6 - 16 * op * roundness
    a = 2 + op * (21 + 8 * roundness)
    k = 1.3 - 21 * smile
    with group(300, 370 + op * 2, 1, -4):
        line(-32, 21 + a * 0.43, 19, 23 + a * 0.45, "a15952", 5, 0.67)
        oval(2, 31 + a * 0.5, 26, 7, "824147", 0.49, 3)
        path = f"M{-w} {k}Q-29 {-3 - 6 * op} 2 {-3 - 7 * op}Q21 {-6 - 7 * op} {w} {k - 1}Q27 {1.62 * a + 3} -7 {a + 1}Q-35 {a} {-w} {k}Z"
        if op > 0.07 or smile > 0.24:
            fill(path, "321623")
            with clip(path):
                if roundness < 0.81 or smile > 0.47:
                    fill(f"M-66-33H60V{2 + smile * 2}Q4 {8 + smile * 3} -65-2Z", "ffeaca", 0.97)
                oval(-2, a + 1, 29, a * 0.46, "ba524b")
        stroke(f"M{-w} {k}Q-29 {-3 - 6 * op} 2 {-3 - 7 * op}Q21 {-6 - 7 * op} {w} {k - 1}", "49242b", 4)
        stroke(f"M-20 {a + 4}Q-5 {a + 9} 12 {a + 4}", "ffd4a2", 2.6, 0.91)
        stroke(f"M{-w - 3} {k - 3}l-5 8", "945653", 3, 0.84)


def hair(t, stretch):
    # Each clump follows the same curl, lit blue by the window and copper by the desk lamp.
    mass = "M119 300Q93 299 69 277Q30 271 26 241Q-11 252-27 213Q1 221 3 196Q-43 183-31 145Q-24 119-9 108Q-43 93-34 60Q-17 77-1 62C-31 16-7-26 48-25Q77-72 126-51C153-100 202-98 225-72Q257-111 317-81Q366-85 379-52C431-59 457-25 442 14Q483 38 446 83Q456 116 416 122Q420 150 391 177Q391 123 353 97Q328 122 288 102Q235 135 211 119Q205 157 173 170Q185 213 148 229Q157 278 119 300Z"
    shape(mass, lg(125, -67, 226, 267, "483b43", "302334", "211d2a", "211a25"), "100f1e", 5)
    with clip(mass):
        fill("M-22 23Q58-42 138-9Q66-23 60 68Q13 52-22 92L-47 56Z", "6b5c5e", 0.56)
        fill("M-45 135Q-2 87 44 114Q-10 146 19 182Q-22 167-45 135Z", "775f5a", 0.43)
        fill(
            "M4 218Q64 185 31 129Q73 151 90 113Q74 170 127 198Q67 182 59 152Q67 204 4 218Z",
            "14101e",
            0.8,
        )
        fill("M67 90Q55 9 138 14Q84-18 59 8Q36 39 67 90Z", "211e2b", 0.82)
        fill("M126 173C55 97 142 95 103 40Q154 55 136 105Q115 143 156 144Z", "5f4548", 0.49)
        fill("M108 8Q122-93 206-78Q168-62 171-17Q150-47 108 8Z", "786062", 0.62)
        fill("M185-31Q224-97 271-70C234-66 258-10 195 26Q226-25 185-31Z", "221829", 0.82)
        fill("M163 113Q144 43 198 25C165 71 220 75 183 145L177 119Z", "0c1323", 0.9)
        fill("M251-86Q335-69 326-14Q317-34 284-31Q260-29 227-8Z", "ad6b4e", 0.54)
        fill("M328-73Q396-59 387-14Q373-45 347-46L367-22Z", "ed9553", 0.63)
        fill("M370-39Q447-39 428 18Q422 0 406-1Q390-29 358-30Z", "efae6c", 0.52)
        fill(
            "M431 14Q459 60 413 80Q422 112 392 132Q406 88 361 74L361 114L388 186L478 75L453 23Z",
            "e8a860",
            0.61,
        )
        stroke(
            "M-7 49C-23 9-4-22 47-23Q79-64 117-51M-25 163Q-37 118 14 105M25 242Q45 223 44 201M-24 219Q-4 238 15 216",
            "8ac8d0",
            6,
            0.64,
        )
        stroke(
            "M229-70Q260-100 307-80Q370-83 378-47Q435-55 441-6M443 16Q477 41 442 78Q450 104 417 119M417 124L397 159",
            "ffbf6e",
            10,
            0.97,
        )
    for strand in (
        "M42 4Q20 29 30 60Q15 98-18 84",
        "M113-37Q53-38 62 42Q64 65 52 79",
        "M197-69Q166-71 152-47Q135-29 148 2",
        "M17 170C10 132 42 102 65 111",
        "M26 228Q60 221 54 178",
        "M129 182Q72 161 95 105Q110 81 99 58",
        "M141 203Q124 188 123 170",
    ):
        stroke(strand, "988988", 3.8, 0.49)
    stroke(
        "M180-67C177-111 233-115 241-67M98-28C91-82 56-86 44-70M-10 147Q-58 107-31 82M21 159Q-30 178-6 201",
        "181b2b",
        4,
    )
    # A long, loose wave falls across the temple. Its tip moves a beat after the head.
    twist = (
        1.28 * sin(2.53 * t)
        - 1.89 * stretch
        + 6.1 * bell(t, 4.35, 0.15)
        - 4.3 * bell(t, 4.57, 0.19)
        - 5.6 * bell(t, 12.51, 0.23)
    )
    with group(284, 12, 1, twist * 0.55, pivot=(284, 12)):
        wave = "M326 28C319 0 292-18 246 7C170 50 253 117 173 162C222 166 261 147 267 104C299 113 347 90 326 28Z"
        fill(wave, "321932", 0.45, 12)
        fill(wave, lg(235, 17, 289, 138, "443338", "2a1b27", "1f1623"))
        fill("M189 158Q243 130 231 77Q221 34 262 26C244 56 279 99 230 138Z", "674944", 0.64)
        stroke("M208 153C281 131 216 59 276 33M151 103C175 176 229 143 211 66", "ae917c", 3, 0.55)
        stroke("M193 159C241 179 279 147 273 114", "191422", 5)
    with group(337, 28, 1, twist, pivot=(337, 28)):
        curl = "M236 55C225-6 324-48 375-6Q419 24 397 76Q385 45 360 47C392 111 334 156 276 143Q326 120 310 81Q291 41 236 55Z"
        with group(-4, 9):
            fill(curl, "58212a", 0.48, 3)
        fill(curl, lg(344, -16, 330, 146, "74483d", "39262b", "241823", "241522"))
        fill("M256 35Q299-15 364 4Q382 9 396 33Q324 0 256 35Z", "d18a57", 0.66)
        fill("M312 36C352 54 378 99 312 130C350 91 335 67 312 36Z", "89604f", 0.7)
        stroke("M250 23C290-23 376-19 397 30M360 45Q395 58 395 91", "ffc77a", 4.8, 0.88)
        stroke("M311 45Q365 103 305 130M274 19Q330-5 371 16", "e9a973", 3.5, 0.65)
        stroke("M300 83C354 138 262 134 282 179M324 132Q369 129 370 94", "161422", 5)
    stroke("M409-1Q437-51 404-68M108 167Q167 215 112 247", "171120", 5, 0.96)
    glow(401, 0, 122, "ffae57", 0.18)


def glasses(t, turn, glance):
    # Rounded charcoal frames. Each lens catches a different line of the file.
    band = lg(152, 187, 420, 275, "4d5968", "161a2b", "4b3d42", "131725", "906249")
    left = "M154 228C157 197 193 185 229 187C274 187 300 204 298 239C297 282 272 308 231 309C189 310 158 282 154 228Z"
    right = "M322 224C323 197 344 183 373 182C407 181 423 199 421 224C420 265 401 294 370 294C339 294 321 264 322 224Z"
    with group(22 * turn - 9 * max(turn, 0), 0):
        stroke("M155 222L94 231L67 240", "111521", 12)
        stroke("M154 218L91 228", "91a9b0", 3.3, 0.71)
        stroke("M298 226Q309 203 323 219", "131321", 12)
        stroke("M298 222Q310 202 323 216", "937267", 3.3)
        for frame, x in [(left, 223), (right, 371)]:
            with group(-2, 5):
                stroke(frame, "412336", 6, 0.49)
            fill(frame, lg(232, 202, 234, 289, "11244333", "8be2e406", "b5edf632"))
            with clip(frame):
                # Never obscure the eyes themselves, including the close-up.
                slide = 12 * sin(1.87 * t) - 33 * turn + 60 * bell(t, 25.92, 0.37)
                with group(x + slide, 232, 1, -9):
                    fill("M-68-58H-47L-5 62H-21Z", "edfff0", 0.089)
                    fill("M-32-50H-27L11 64H7Z", "fff7db", 0.105)
                with group(x, 278):
                    strength = glance * (0.32 + 0.5 * smooth(t, 22.12, 23.0))
                    reflect = pulse(t, 23.87, 24.8, 26.29, 26.8)
                    if reflect:
                        # See the reflected readout even on the lit side of his face.
                        fill(
                            "M-91-33L92-43V18L-91 37Z",
                            lg(0, -36, 0, 21, "091f3400", "112c45ad", "14283e83", "0f203900"),
                            0.87 * reflect,
                        )
                        at = "19:42" if x == 223 else "19:46"
                        z = 0.55 + 0.44 * bell(t, 25.05 if x == 223 else 25.7, 0.46)
                        with group(2, -2 if x == 223 else -9, -1, -5, sy=1):
                            text(
                                at,
                                0,
                                0,
                                21 if x == 223 else 18,
                                "cbfff1" if x == 223 else "ffe9bd",
                                "mono",
                                600,
                                "center",
                                a=reflect * z,
                            )
                    for n in range(3):
                        y = 1 - 6.5 * n
                        line(
                            -58 + slide * 0.12,
                            y,
                            -12 + slide * 0.12,
                            y - 2,
                            "9ff8e5",
                            2.6,
                            0.39 * strength * (1 - reflect),
                        )
                    line(4, -5, 47, -7, "cbfef0", 3, 0.35 * strength * (1 - reflect))
            stroke(frame, "141422", 9.8)
            stroke(frame, band, 5.2)
        stroke("M160 209Q195 177 259 190M339 192Q377 170 408 188", "baada0", 3, 0.82)
        stroke("M186 295Q203 310 237 308M383 291Q407 285 417 249", "7bbabc", 2.4, 0.81)
        stroke("M264 192Q286 199 291 212M399 187Q418 193 420 215", "ffe4af", 3.7, 0.84)
        rect(144, 211, 20, 15, "161828", r=5)
        oval(151, 218, 2.5, 2.5, "b6a087")
        glow(290, 204, 20, "ffca75", 0.18 + 0.49 * bell(t, 4.10, 0.16))
        glow(416, 204, 38, "b7fff4", 0.17 + 0.42 * bell(t, 25.16, 0.21))


def face(t, op, roundness, bl, look, smile, worry, turn, glance):
    jaw = op * 9
    h = 22 * turn - 9 * max(turn, 0)
    d = f"M71 268Q44 108 143 49Q287-32 365 70Q404 110 394 209L405 273Q414 316 388 371L365 {431 + jaw}Q355 {464 + jaw} 308 {481 + jaw}L248 {482 + jaw}Q200 {473 + jaw} 145 407L92 331Z"
    shape(d, lg(84, 306, 367, 150, "935361", "ce8174", "f2b18e", "ffddba"), INK, 4.3)
    with clip(d):
        fill(
            "M172 132Q160 170 127 205L176 216Q146 267 177 317L148 340L233 512L19 347L108 12L428 18L394 179L350 92Q265 181 172 132Z",
            "773e4d",
            0.63,
        )
        fill(
            "M164 155Q231 174 305 110L258 163Q308 156 358 117L386 197L404 147L391 41L154 79Z",
            "ad5e54",
            0.43,
        )
        fill(
            "M246 317L300 282L308 215L245 170L359 118Q332 161 356 200L328 211L349 291L328 323Z",
            "fff0c7",
            0.42,
        )
        fill("M178 299L253 287L291 313L216 347L175 327Z", "e18a76", 0.55)
        oval(222, 306, 59, 28, "dc594e", 0.19, 16)
        oval(382, 289, 30, 18, "d95247", 0.31, 9)
        # Angular jaw, short evening stubble, lit lower lip and a nick in one eyebrow.
        with group(0, jaw):
            fill(
                "M93 242L144 247L161 330Q191 375 236 392L278 421L345 413L398 333L418 442L371 502L222 522L119 421Z",
                lg(143, 300, 367, 453, "392a38", "533746", "955b54", "834c44"),
                0.74,
            )
            fill("M224 376L252 355Q305 335 349 356L363 371L325 361L296 357Z", "663d3a", 0.53)
            fill("M208 410L256 433L325 429L345 418Q322 457 265 457Z", "ffb489", 0.24)
            # Confine the stubble to the beard. Keep the lips and bridge clean in close-up.
            with clip(
                "M135 262L150 261Q161 362 239 389L278 423L343 416L387 350L364 425L304 486H208L138 414Z"
            ):
                rng = Random(62)
                for _ in range(415):
                    x, y = rng.uniform(137, 378), rng.uniform(297, 488)
                    line(
                        x,
                        y,
                        x + rng.uniform(1, 4.5),
                        y - rng.uniform(5, 8),
                        "3b2730",
                        rng.uniform(1.6, 3.2),
                        0.49,
                    )
                    if x > 292 and rng.random() < 0.2:
                        line(x + 3, y + 1, x + 4, y - 4, "ffd7ab", 1.9, 0.49)
        with group(h, 3 * smile):
            fill(
                "M295 207L312 238L309 296L297 308L313 323L349 317L358 289L332 276L328 212Z",
                "b1695d",
                0.86,
            )
            fill("M320 211L344 281L364 300Q354 315 326 310L307 302L319 283Z", "ffd2ae")
            stroke("M339 266L363 296Q366 300 356 304", "ffe5bb", 5)
            stroke("M310 314Q319 319 324 316M341 317L354 308", "934d47", 3.8)
            stroke("M323 335L324 327", "a6534b", 4, 0.65)
            width = 0.795 - 0.063 * smile + 0.076 * worry
            eye(
                227,
                237,
                1.16,
                width,
                look[0],
                look[1],
                bl,
                worry - 0.3 - 0.11 * smile + 0.62 * bell(t, 4.84, 0.47) + 0.34 * bell(t, 25.63, 0.31),
                light=0.43 + glance * 0.46,
                cool_iris=True,
            )
            eye(
                365 - 11 * max(turn, 0),
                230,
                0.85 - 0.07 * max(turn, 0),
                width,
                look[0],
                look[1],
                bl,
                worry - 0.28 - 0.09 * smile,
                True,
                light=0.43 + glance * 0.46,
                cool_iris=True,
            )
            fill("M180 252Q217 271 257 254Q232 285 188 270Z", "86404e", 0.29)
            stroke("M186 268Q229 282 251 261", "b06663", 2.8, 0.68)
            stroke("M273 218Q293 222 293 246", "b16956", 2.6, 0.5)
            # A few freckles under the lenses remain visible through the blue cast.
            for px, py, r in (
                (197, 297, 2),
                (210, 303, 1.9),
                (223, 311, 2.8),
                (235, 294, 2.4),
                (243, 305, 1.8),
                (259, 289, 2.4),
                (265, 302, 2.2),
                (279, 300, 1.9),
                (289, 286, 2),
                (373, 293, 2.2),
                (389, 287, 2),
            ):
                oval(px, py, r, r * 0.84, "a65b43", 0.53)
            with group(8, 0):
                lip(op, roundness, smile)
        # The window leaves the near cheek in shadow. Keep both catchlights.
        fill(
            "M-5 30L411-2L324 124L292 183L267 207L174 231L226 265L168 335L257 477L340 490L268 515H-5Z",
            lg(125, 168, 307, 244, "151a33", "172239", "2d223b"),
            0.41,
        )
        stroke("M259 182L263 196", "f5b18d", 3.6, 0.88)
        stroke("M209 161L257 150M238 139L264 135", "965956", 2.2, 0.44)
        stroke(
            "M382 58Q403 157 389 207L399 292Q401 334 382 363L367 411Q351 463 305 479", "ffe1a4", 9, 0.78
        )
        stroke("M394 124L398 224M409 283L391 340", "caf8ea", 8, 0.52 * glance)
    hair(t, turn * 4)
    glasses(t, turn, glance)
    shape(
        "M130 266Q85 206 60 240Q35 279 81 319Q107 348 129 326L143 307Z",
        lg(59, 284, 149, 306, "e29573", "b76860", "76404d"),
        "42202a",
        4,
    )
    stroke("M66 276Q56 230 98 256Q116 272 107 308L86 284", "8b4342", 6, 0.92)
    stroke("M59 258Q63 223 98 246M82 316L107 326", "ffbf8c", 5)
    # Matte earbud with one small green status light on connection.
    with group(*EARBUD, 1, 9):
        oval(0, 5, 22, 24, "42202c", 0.73, 3)
        shape(
            "M18-10Q26 5 13 15L12 55Q8 68-8 63L-11 18Q-27 9-21-8Q-17-22 2-23Q13-22 18-10Z",
            lg(-12, -12, 16, 41, "adb6b6", "34465a", "212e42", "0b1724"),
            "2c2c37",
            3.5,
        )
        oval(-8, -6, 9, 5, "40505c")
        line(-8, 12, -6, 49, "a8bcbd", 2)
        oval(0, 46, 3, 4, "9ffbd6")
        glow(0, 44, 27, "61dfbf", 0.31 * glance)
    glow(395, 259, 139, "9be3ce", 0.18 * glance)


def gesture(t):
    # The actor's attention moves between his monitor, Mark, the phone and the family file.
    turn = anim(
        t,
        (0, -0.24),
        (1, -0.21),
        (1.61, 0.46),
        (3.46, -0.29),
        (3.97, -0.23),
        (4.43, 0.47),
        (5.17, 0.53),
        (6.42, 0.45),
        (8.62, 0.63),
        (10.1, 0.61),
        (11.82, 0.34),
        (12.52, -0.55),
        (13.9, -0.19),
        (15.43, -0.14),
        (16.55, 0.06),
        (17.51, 0.21),
        (19.2, -0.13),
        (20.79, -0.51),
        (21.66, -0.69),
        (24.06, -0.35),
        (26.16, -0.29),
        (27.48, 0.84),
        (29.6, 0.67),
        (30.49, 0.49),
        (32.6, 0.32),
        (34.72, 0.76),
        (35.78, 0.53),
        (36.98, -0.73),
        (40.01, -0.27),
        (41.72, -0.19),
        (44.49, -0.4),
    )
    glance = smooth(t, 11.88, 12.65)
    gaze = anim(
        t,
        (0.94, -0.86),
        (1.04, 0.88),
        (3.81, -0.61),
        (4.016, -0.45),
        (4.16, 0.55),
        (5.12, 0.85),
        (11.59, 0.72),
        (11.75, -0.94),
        (12.79, -0.94),
        (13.15, -0.26),
        (14.4, -0.23),
        (14.57, 0.51),
        (16.28, 0.46),
        (16.44, -0.52),
        (18.38, -0.61),
        (20.38, -0.26),
        (20.52, -0.94),
        (22.98, -0.88),
        (23.22, -0.11),
        (24.78, -0.47),
        (25.24, -0.92),
        (25.55, -0.19),
        (26.43, -0.29),
        (26.54, 0.93),
        (30.8, 0.9),
        (32.44, 0.42),
        (35.65, 0.58),
        (35.83, -0.83),
        (38.47, -0.48),
        (38.66, 0.48),
        (40.49, 0.19),
        (42.89, -0.35),
        (43.43, -0.15),
        (45.81, -0.25),
    )
    down = pulse(t, 11.67, 11.91, 12.68, 13.27)
    y = anim(
        t,
        (0.95, 0.19),
        (1.07, -0.77),
        (3.83, 0.79),
        (4.015, 0.58),
        (4.17, -0.81),
        (10.76, -0.88),
        (11.68, -0.71),
        (12.27, 0.5),
        (13.21, -0.04),
        (15.31, -0.21),
        (16.39, 0.33),
        (19.17, 0.22),
        (21.55, 0.69),
        (22.78, 0.36),
        (24.57, 0.03),
        (25.5, 0.72),
        (26.41, 0.5),
        (26.62, -0.68),
        (30.63, -0.78),
        (33.9, -0.71),
        (35.79, -0.82),
        (36.02, 0.48),
        (37.77, 0.26),
        (40.2, -0.05),
        (43.6, 0.11),
        (45.68, 0.55),
    )
    worry = anim(
        t,
        (0, 0.22),
        (2, 0.13),
        (3.6, -0.25),
        (4.5, 0.58),
        (5.8, 0.24),
        (8, -0.14),
        (10.4, -0.22),
        (11.11, -0.15),
        (13.4, 0.13),
        (15.5, 0.45),
        (16.93, 0.7),
        (18.3, 0.78),
        (20.94, 0.4),
        (23.2, 0.4),
        (25.98, 0.68),
        (27.4, 0.82),
        (29.59, 0.38),
        (31.21, 0.94),
        (33.1, 0.43),
        (34.32, 0.6),
        (36.28, 0.08),
        (38.19, 0.39),
        (39.31, 0.55),
        (45.04, 0.82),
    )
    tilt = anim(
        t,
        (0, 2),
        (1.07, 4),
        (1.68, -6),
        (3.65, 9),
        (3.99, 7),
        (4.54, -4.8),
        (5.36, -5),
        (6.23, -1),
        (9.97, -6),
        (11.09, 2),
        (11.7, -6),
        (12.61, 7),
        (13.01, 3),
        (13.91, 0),
        (15.91, -5),
        (16.82, -1),
        (18.58, 3),
        (19.92, 0),
        (20.48, 4),
        (21.44, 7),
        (22.2, 3),
        (26.69, 4),
        (27.74, -7),
        (29.06, -4),
        (31.98, -6),
        (34.11, -1),
        (35.66, -3),
        (36.44, 3),
        (37.01, -1),
        (38.52, 3),
        (39.03, -4),
        (41.73, 0),
        (45.88, 4),
    )
    smile = 0.32 * pulse(t, 2.7, 3.93, 5.34, 6.36) + 0.68 * pulse(t, 7.87, 10.31, 11.63, 13.4)
    f = blink(
        t,
        1.29,
        4.075,
        6.44,
        9.26,
        11.94,
        14.36,
        16.99,
        20.48,
        22.32,
        24.69,
        27.08,
        31.26,
        34.14,
        35.89,
        38.93,
        41.82,
        45.67,
    )
    return turn, glance, gaze, bound(y + down * 0.4, -1, 1), worry, tilt, smile, f


def pencil_hand(t):
    # The pencil rises in the cut from the notebook. Evan props his chin on a
    # knuckle for a moment while Mark tells him about the family.
    if not 3.65 <= t < 11.9:
        return
    x = anim(
        t,
        (3.65, 140),
        (4.1, 145),
        (4.88, 110),
        (5.32, 149),
        (5.75, 136),
        (9.14, 235),
        (10.3, 228),
        (11.09, 203),
        (11.32, 132),
        (11.97, 184),
    )
    y = anim(
        t,
        (3.65, 692),
        (4.22, 579),
        (4.68, 611),
        (5.03, 567),
        (5.66, 604),
        (9.25, 516),
        (10.49, 524),
        (10.84, 533),
        (11.31, 626),
        (11.96, 1080),
    )
    angle = anim(
        t,
        (3.65, 26),
        (4.04, 17),
        (4.76, 12),
        (5.22, -5),
        (5.79, 7),
        (9.21, 1),
        (10.96, -3),
        (11.47, 10),
        (11.89, 31),
    )
    roll = anim(
        t, (3.65, 7), (4.16, -3), (4.71, 8), (5.24, 18), (5.72, 6), (9.37, 17), (10.7, 16), (11.62, 6)
    )
    with group(x, y, 1.05, angle):
        oval(-61, 108, 114, 182, "070c1e", 0.54, 25)
        # Loose fleece sleeve traveling with his wrist.
        shape(
            "M-139 212L-6 239Q34 238 21 312L-12 541L-74 816H-489L-330 430Q-318 376-299 342Q-290 286-227 281Q-237 229-139 212Z",
            lg(-283, 307, 1, 388, "5c7c83", "304f5e", "182b40", "0d1a2b"),
            "081427",
            5,
        )
        stroke("M-298 356Q-273 283-217 287Q-228 255-184 237M-329 427L-285 395", "91bcbb", 7, 0.55)
        fill("M-221 286Q-114 349-63 328L-107 363L-181 323L-230 326L-205 310Z", "132538", 0.84)
        fill("M-62 331L-12 321L-26 540L-224 728L-154 415Z", "0b1b2e", 0.67)
        edge = "351e2b"
        # Palm and thumb behind the pencil. A high knuckle catches the lamp.
        d = "M-189 191L-121 78L-102 17Q-76-44-18-39L58-38L110-22Q137-16 118 24L75 59L71 85Q30 141-15 152L-55 263Z"
        shape(d, lg(-67, -31, 39, 152, "ffd0a1", "e39880", "b16460", "724052"), edge, 5)
        fill("M-109 71L-82 115L-47 145L-16 158L-64 246L-109 221L-131 208Z", "6b3946", 0.57)
        stroke("M90-25L109-22Q137-13 119 11", "ffd18a", 4, 0.94)
        # Bent fingers are supported against one another. The last two
        # follow the grip as it loosens, with the shortest nearest his cuff.
        for j, (x0, y0, s, theta) in enumerate(
            [(-54, 92, 0.76, 22), (-22, 66, 0.91, 11), (4, 36, 0.99, 1)]
        ):
            with group(x0, y0, s, theta + roll * 0.13):
                shape(
                    "M-65-11Q-60-29-41-30L9-31Q21-31 30-26L69-11Q82-6 79 8L73 21Q67 33 51 29L14 18L-23 20Q-42 22-48 27Q-68 31-67 13Z",
                    lg(-32, -26, 14, 32, "ffc193", "eda98b", "b97264", "834953"),
                    edge,
                    3.8,
                )
                fill("M-56-12Q-39-28-19-22L14-20L39-11L12-9L-22-16Q-47-13-52 1Z", "ffcd97", 0.61)
                stroke("M21-23L12-4M18-9L18-3M55-10L43 11", "9e5353", 2.6, 0.85)
                stroke("M-42-28L14-28L64-11Q85-6 72 12", "ffc878", 4, 0.83 - 0.14 * (2 - j))
        # The sharpened pencil is clamped between the index and middle fingers.
        with group(49, 6, 1, roll):
            line(-275, 5, 77, 6, "190f20", 18, 0.48, 5)
            shape(
                "M-283-8L78-9L119 0L78 9L-283 9Z",
                lg(0, -7, 0, 10, "ffa14e", "d57034", "7d3536"),
                "321f2a",
                3,
            )
            rect(-279, -3, 354, 5, "feb350", 0.77)
            line(-276, -7, 74, -7, "ffce71", 2, 0.99)
            fill("M75-8L118 0L75 9L79 2L73-3Z", "ffce8a")
            fill("M79 2L118 0L75 9Z", "ac6845")
            fill("M104-3L120 0L105 4Z", "0e1828")
            rect(-284, -8, 27, 16, "cb735b", r=4)
            rect(-268, -9, 24, 19, lg(0, -9, 0, 9, "a9c9c5", "605969", "182d44"))
            for k in (-265, -259, -251):
                line(k, -7, k, 7, "152234", 2, 0.89)
            line(-272, -6, -247, -6, "e5d49e", 2.5)
        with group(1, 1, 1, roll * 0.13):
            shape(
                "M-77-6Q-56-46-29-50L19-58Q33-61 50-50L94-22Q114-11 101 10Q93 24 74 15L21-8L-25 0L-53 28",
                lg(-14, -54, 11, 13, "ffdaab", "efa38a", "ca7b6c", "a75c5c"),
                edge,
                4,
            )
            fill("M-62-12L-36-42L20-54L52-44L26-36L-24-32Z", "ffe6c1", 0.46)
            fill("M-92 38Q-84-19-54-29L-63 4L-41-7L-77 43Z", "e79f81")
            stroke("M31-46Q19-37 20-22M26-29L25-22M-34-37L-24-27", "bf7164", 3, 0.7)
            shape(
                "M76-23Q86-27 99-14Q106-7 100 3Q91 5 73-8Z",
                lg(92, -17, 85, -3, "ffd7af", "f0af95", "d88874"),
                "97473d",
                2,
            )
            stroke("M-39-45L18-57Q31-62 49-51L92-24", "fff0cb", 4.5)
            stroke("M-102 16L-120 74L-157 137", "8ed3c8", 6, 0.51)
        # Worn ribbing. Its folds continue into the bunched sleeve.
        with group(-125, 205, 1, 24):
            shape(
                "M-96-22Q-51-42 69-36Q98-39 100-22L99 63Q39 87-112 66L-105 9Z",
                lg(-102, -25, 98, 43, "4b6f79", "2a4659", "152737", "0b1829"),
                "081225",
                5,
            )
            for u in range(-90, 91, 12):
                line(u, -19 - 8 * (1 - (u / 100) ** 2), u - 4, 62, "93aaa7", 2.8, 0.45)
            stroke("M-97-21Q-62-41 71-36", "91b2ad", 4, 0.72)
            stroke("M-103 56Q-11 74 96 58", "466071", 4, 0.66)


def listening_pose(t):
    # The finger touches the outer rim of the earbud in head space.
    reach = pulse(t, 15.74, 16.47, 17.46, 18.29)
    loose = 1 - reach
    cx, cy = EARBUD
    x = cx - 13 - 112 * loose - 61 * sin(pi * reach)
    y = cy + 4 + 454 * loose
    return reach, (x, y)


def listen_hand(t):
    # As he hears "can't confirm", he holds the earbud closer.
    reach, (x, y) = listening_pose(t)
    if not reach:
        return
    loose = 1 - reach
    angle = 13 * loose + 1.8 * sin(5.1 * t) + 4 * bell(t, 17.41, 0.34)
    edge = "432639"
    with group(x, y, 1, angle):
        oval(-99, 180, 122, 184, "0b0e22", 0.29, 27)
        oval(5, 5, 25, 27, "100a1b", 0.82 * reach, 8)
        oval(40, 141, 71, 95, "1d1024", 0.54 * reach, 10)
        # From the outside of his right hand the thumb sits behind the ear.
        # The wrist is over the shoulder, the index on the earpiece.
        shape(
            "M-203 249Q-137 259-44 275L14 325L-29 727H-522L-317 387Q-312 324-259 313Z",
            lg(-256, 289, -61, 333, "42616e", "172d43", "0f1c2f"),
            "0b1522",
            5,
        )
        shape(
            "M-153 215Q-173 177-150 132L-110 69Q-98 30-76 39Q-60 46-65 72L-103 131L-68 176L-126 255Z",
            lg(-176, 109, -111, 88, "da907a", "c97d6c", "994e50"),
            edge,
            4.4,
        )
        stroke("M-156 159L-142 125L-110 70", "fac293", 4)
        stroke("M-110 94L-98 96M-113 100L-102 103", "8a454a", 3, 0.82)
        palm = "M-172 274L-147 201Q-140 169-95 118L-48 103Q18 77 46 124L70 179Q74 217 50 228L20 248Q-13 265-47 313L-68 360L-204 296Z"
        shape(palm, lg(-119, 122, 3, 254, "efb697", "df917a", "b5655c", "884852"), edge, 4)
        fill("M-43 240L-63 284L-5 228L-13 188L24 207L55 205L26 250L-60 348L-151 329Z", "833d4c", 0.53)
        stroke("M-88 168L-117 235M-61 190L-93 252M-33 224L-52 247", "af6457", 3.5, 0.71)
        stroke("M-150 206L-175 274", "b1e1cc", 5, 0.92)
        # The middle finger bends at the second joint, with the other two
        # progressively shorter and folded farther into the palm.
        for j, (xx, yy, sc, rot) in enumerate(
            [(14, 207, 0.70, 33), (-16, 172, 0.88, 20), (-49, 148, 1.0, 5)]
        ):
            with group(xx, yy, sc, rot + loose * (j + 1) * 4):
                shape(
                    "M-25 9Q-24-8-13-22L21-71Q27-84 47-82C91-81 99-66 106-38C111-16 97-3 82-12Q68-17 62-33L49-35L18 14Q9 29-3 28",
                    lg(5, -77, 59, -6, "ffce9e", "e5987c", "c67663", "924855"),
                    edge,
                    4.2,
                )
                fill("M-21 2L18-67L32-78L61-71L28-61L-4-9Z", "ffc791", 0.53)
                fill("M29-18L56-54Q77-32 105-25Q104-9 87-11Q71-13 62-33L49-35L17 13Z", "743a43", 0.54)
                stroke("M11-58Q24-87 64-76", "fff0b9", 3.3, 0.81)
                stroke("M31-69L36-53M37-69L39-60M69-70L63-61", "9c564e", 2.9, 0.84)
                stroke("M-16 5Q-11-4 2-4", "f1a578", 3.5, 0.89)
        # Index pad against the outside rim, with just the tip of the nail visible.
        shape(
            "M-108 149Q-110 127-92 81L-43 15L-18-9Q-7-20 10-12Q31 4 15 24L-6 45L-37 98L-53 131Q-64 158-82 175",
            lg(-50, 2, 23, 63, "ffe0b3", "f8b694", "e18b74", "a35957"),
            edge,
            4.3,
        )
        fill("M-101 124L-88 85L-42 30L-72 92Z", "ffd2a0", 0.58)
        stroke("M-87 75L-36 6L-19-8", "ffe0aa", 4.8)
        stroke("M-52 33Q-44 48-28 48M-47 45L-38 50M-78 88L-58 103M-71 99L-64 105", "9d5249", 3, 0.73)
        shape(
            "M-1-10Q20-11 18 6Q15 19-3 29Q-17 27-22 12Z",
            lg(-15, 1, 6, 24, "ffe0b7", "ffbda1", "cc7c70"),
            "b1655e",
            2.5,
        )
        stroke("M-17 7L-1-7L10-6", "fff2ca", 3.3)
        with group(-120, 292, 1, 28):
            shape(
                "M-87-20Q-32-41 84-26L91 69Q-20 52-111 80Z",
                lg(-102, -25, 98, 43, "4b6f79", "2a4659", "152737", "0b1829"),
                "081225",
                5,
            )
            for i in range(-79, 86, 12):
                line(i, -19 - 7 * (1 - (i / 100) ** 2), i - 5, 59, "93aaa7", 3, 0.52)
            stroke("M-85-18Q-57-38 84-26", "91b2ad", 4, 0.77)


def evan(t):
    turn, glance, gaze, y, worry, tilt, smile, blinkval = gesture(t)
    op, roundness = voice("evan", t)
    inhale = 3.8 * sin(1.61 * t) + bell(t, 27.25, 0.42) * 11
    lean = (
        34 * pulse(t, 2.52, 3.48, 4.04, 4.67)
        + 24 * pulse(t, 12.08, 13.25, 25.97, 27.95)
        + 19 * smooth(t, 35.73, 36.94)
    )
    with group(lean, 458 - inhale, 1, lean * 0.068, pivot=(0, 458)):
        hoodie(t)
        with group(
            176 + turn * 28,
            409 - inhale * 0.39 + 4 * op + 3.1 * sin(3.04 * t),
            1 + 0.19 * turn * 0.40,
            tilt,
            sy=1,
            pivot=(176, 409),
        ):
            face(t, op, roundness, blinkval, (gaze, y), smile, worry, turn, glance)
            listen_hand(t)
        pencil_hand(t)
