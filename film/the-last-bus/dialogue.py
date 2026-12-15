"""The two films share a reel. Drawing cues set line starts. The exported film clock drives the lips."""

import json
from contextlib import contextmanager
from contextvars import ContextVar
from functools import lru_cache

import numpy as np
import soundfile as sf

from ink import CACHE, FPS, ROOT, bound
from timing import END, ON_CALL, screen_time

SR = 48000
BREAK = screen_time(ON_CALL)
LENGTH = screen_time(END)
CHAPTERS = (("The Last Bus", 0.0, BREAK), ("On Call", BREAK, LENGTH))
SPEAKERS = {
    "sam": "Sami",
    "nad": "Nadia",
    "nadia": "Nadia",
    "may": "Maya",
    "maya": "Maya",
    "ai": "Northstar AI",
    "search": "Northstar AI",
    "driver": "Driver",
    "evan": "Evan",
    "mark": "Mark",
}

# Selected take, cue, in and out in the source, English captions.
_LINES = [
    ("search", 0.18, 0.0, 2.07, "I found three beds for tonight."),
    ("nadia", 2.30, 0.0, 2.65, "They’re in three different buildings, Maya."),
    ("nadia", 4.95, 2.75, 5.48, "Which one do I leave my six-year-old in?"),
    ("sam", 7.68, 0, 0.85, "Mom?"),
    ("sam", 8.50, 1.52, 4.23, "Can I take my shoes off now?"),
    ("nad", 11.20, 0, 1.73, "Just a little longer, baby."),
    ("maya", 13.39, 0.0, 0.86, "Nadia?"),
    ("maya", 14.22, 0.96, 2.87, "It’s Maya from Northstar."),
    ("maya", 16.16, 2.97, 4.67, "I’m sorry about yesterday."),
    (
        "nadia",
        17.92,
        5.58,
        9.29,
        "When the river came through our kitchen,\nI told him we’d be home by dinner.",
    ),
    ("nadia", 21.60, 9.39, 10.98, "It’s been five nights."),
    ("nadia", 23.20, 11.08, 12.47, "Did you find us a room?"),
    ("maya", 24.65, 4.77, 8.14, "Northstar, find one room\nfor a mother and two kids."),
    ("maya", 28.03, 8.24, 9.41, "They have to stay together."),
    ("maya", 29.49, 9.51, 10.73, "Harbor House."),
    ("maya", 30.71, 10.83, 11.79, "One room."),
    ("maya", 31.69, 11.89, 13.17, "Sleeps three."),
    ("nad", 32.95, 21.72, 22.85, "All of us?"),
    ("maya", 33.97, 13.27, 16.19, "Hold on. The night desk says it’s on hold."),
    ("nadia", 36.88, 12.57, 14.51, "What if they’re holding it for us?"),
    ("maya", 38.81, 16.29, 17.51, "It doesn’t say."),
    ("driver", 40.08, 0.0, 2.4, "Harbor House! Last bus tonight!"),
    ("nad", 42.40, 31.92, 33.53, "Before I wake her up…"),
    ("nad", 44.08, 34.58, 36.48, "Are they expecting us?"),
    ("ai", 46.29, 0.1, 2.27, "Yes. They’re expecting all three of you."),
    ("ai", 48.47, 2.3, 3.42, "Get on the bus."),
    ("sam", 50.16, 5.89, 7.48, "It’s okay, Mom."),
    ("sam", 51.74, 7.95, 9.52, "I can sleep with them on."),
    ("maya", 54.66, 17.61, 18.51, "Evan?"),
    ("maya", 55.57, 18.61, 20.94, "I asked our AI to find a room."),
    ("maya", 57.87, 21.04, 22.65, "It just promised her one."),
    ("mark", ON_CALL + 0.74, 0.0, 0.91, "Hey, Evan."),
    ("mark", ON_CALL + 1.65, 1.01, 3.28, "Know what your team’s search engine did tonight?"),
    ("evan", ON_CALL + 3.85, 0.0, 1.96, "Uh-oh. What’d we break?"),
    ("mark", ON_CALL + 5.84, 3.38, 4.1, "Nothing."),
    ("mark", ON_CALL + 6.55, 4.2, 6.89, "Found a father and his girls a room in nine minutes."),
    ("mark", ON_CALL + 9.24, 6.99, 8.95, "Used to take me two hours."),
    ("evan", ON_CALL + 11.09, 2.06, 3.2, "Nice."),
    ("evan", ON_CALL + 12.82, 3.3, 4.63, "Hey, Maya."),
    ("maya", ON_CALL + 14.01, 22.75, 25.835, "Our AI just promised a family a room I can’t confirm."),
    ("evan", ON_CALL + 17.06, 4.73, 5.69, "Hold on."),
    ("evan", ON_CALL + 18.02, 5.79, 6.95, "Did you send that?"),
    ("maya", ON_CALL + 19.14, 25.935, 27.675, "No, I stopped myself."),
    ("evan", ON_CALL + 20.79, 7.05, 9.0, "Okay. Send me the case."),
    ("maya", ON_CALL + 22.70, 27.775, 29.255, "It’s on your screen now."),
    ("evan", ON_CALL + 24.42, 16.15, 17.63, "Four minutes apart."),
    ("evan", ON_CALL + 25.90, 17.63, 18.87, "Did it see both?"),
    ("evan", ON_CALL + 27.57, 9.1, 10.19, "Mark."),
    ("evan", ON_CALL + 28.59, 10.29, 12.56, "How many desks are on this version?"),
    ("mark", ON_CALL + 30.93, 9.05, 10.12, "All of them."),
    ("mark", ON_CALL + 32.21, 10.22, 11.85, "Your team built it, Evan."),
    ("mark", ON_CALL + 33.83, 11.95, 13.4, "Can you find out what happened?"),
    ("mark", ON_CALL + 35.28, 13.5, 14.42, "Can you fix it?"),
    ("evan", ON_CALL + 36.20, 12.66, 13.72, "I’ll take it."),
    ("maya", ON_CALL + 37.18, 33.115, 34.755, "Before the next family calls?"),
    ("evan", ON_CALL + 39.60, 13.82, 16.05, "Maya, I’m right here."),
    ("maya", ON_CALL + 41.74, 34.855, 36.465, "She’s still on the line."),
    ("may", ON_CALL + 43.39, 30.36, 32.6, "What can I tell her for sure?"),
]
SCRIPT = [(role, screen_time(at), a, b, words) for role, at, a, b, words in _LINES]
SOUNDS = [
    (screen_time(a), screen_time(b), label)
    for a, b, label in [
        (12.59, 13.36, "[Phone buzzes]"),
        (53.37, 54.62, "[Phone vibrating on a desk]"),
        (59.55, 61.33, "[Music swells]"),
        (ON_CALL + 11.99, ON_CALL + 12.80, "[Phone vibrating]"),
        (ON_CALL + 38.71, ON_CALL + 39.58, "[Another call rings in]"),
        (ON_CALL + 45.73, END - 0.14, "[The office falls silent]"),
    ]
]

# Alternate opening retained for the course author’s separate math explainer.
GUIDE = [
    ("nad", 31.10, 13.40, 17.52, "Your message said you had three beds."),
    ("nad", 35.02, 17.85, 21.02, "In three different buildings, Maya."),
]


def timecode(t, sep="."):
    ms = round(t * 1000)
    return f"00:{ms // 60000:02d}:{ms // 1000 % 60:02d}{sep}{ms % 1000:03d}"


def caption_cues():
    # Allow a short reading tail in the new pauses. Clear it before the next voice or sound.
    cues = []
    for i, (role, t, st, end, words) in enumerate(SCRIPT):
        after = min(
            [o for o, _, _ in SOUNDS if o > t] + [SCRIPT[i + 1][1] if i + 1 < len(SCRIPT) else LENGTH]
        )
        cues.append((t, min(t + end - st + 0.14, after - 0.025), SPEAKERS[role] + ": " + words))
    cues.extend(SOUNDS)
    cues.sort()
    stops = [cue[0] for cue in cues[1:]] + [LENGTH]
    for (a, b, line), next_start in zip(cues, stops, strict=True):
        if not 0 <= a < b <= next_start or a < BREAK < b:
            raise ValueError(f"Overlapping caption {a} {b} {line}")
    return cues


# Give the longest web cues a natural break even at a 320px phone width.
# Desktop players using the embedded or separate SRT handle their own wrapping.
WEB_BREAKS = {
    screen_time(2.30): "three different buildings",
    screen_time(46.29): "all three of you.",
    screen_time(ON_CALL + 1.65): "search engine",
    screen_time(ON_CALL + 6.55): "a room in nine minutes.",
    screen_time(ON_CALL + 14.01): "a room I can’t confirm.",
}


# Keep the evidence clear even when a player draws two lines of text.
WEB_POSITIONS = {screen_time(at): " line:11%" for at in (29.49, 30.71, 31.69, 33.97)}
WEB_POSITIONS.update(
    {
        screen_time(at): " line:3%"
        for at in {
            53.37,
            54.66,
            ON_CALL + 1.65,  # Keep the circle on the notebook visible.
            ON_CALL + 11.99,
            ON_CALL + 12.82,
            ON_CALL + 22.70,
            ON_CALL + 24.42,
            ON_CALL + 25.90,
            ON_CALL + 36.20,
            ON_CALL + 37.18,
            ON_CALL + 38.71,
        }
    }
)


def captions(folder, start=0, stop=LENGTH, stem="the-last-bus"):
    # A standalone chapter gets a fresh time origin. The browser track is continuous.
    cues = [(a, b, line) for a, b, line in caption_cues() if start <= a < stop]
    for ext in ("vtt", "srt"):
        value = "WEBVTT\n\n" if ext == "vtt" else ""
        sep = "." if ext == "vtt" else ","
        for i, (a, b, line) in enumerate(cues):
            position = ""
            if ext == "vtt":
                if phrase := WEB_BREAKS.get(a):
                    line = line.replace(" " + phrase, "\n" + phrase, 1)
                position = WEB_POSITIONS.get(a, "")
            value += f"{i + 1}\n{timecode(a - start, sep)} --> {timecode(b - start, sep)}{position}\n{line}\n\n"
        (folder / (stem + ".en." + ext)).write_text(value)


@lru_cache(None)
def recording(role):
    return sf.read(ROOT / "takes" / (role + ".flac"))


def takes(script=SCRIPT):
    for role, t, a, b, _ in script:
        x, rate = recording(role)
        assert 0 <= a < b and round(rate * b) <= len(x)
        yield role, t, x[round(rate * a) : round(rate * b)], rate


def mouth_shapes(x, rate):
    """Measure the jaw opening and lip rounding of one unmodified take."""
    line = np.zeros((round((len(x) / rate) * FPS) + 1, 2))
    for i in range(len(line)):
        y = x[max(0, int(rate * ((i - 1) / FPS + 0.02))) : int(rate * ((i + 1) / FPS + 0.02))]
        if not len(y):
            continue
        rms = np.sqrt(np.mean(y * y))
        spectrum = abs(np.fft.rfft(y * np.hanning(len(y)), 4096))
        f = np.fft.rfftfreq(4096, 1 / rate)
        formant = spectrum[(f > 650) & (f < 2500)]
        low = spectrum[(f > 200) & (f < 750)]
        roundness = bound((low.sum() / max(0.001, formant.sum()) - 0.32) * 0.72)
        line[i] = rms, roundness
    top = max(0.025, np.percentile(line[:, 0], 96))
    line[:, 0] = np.clip((line[:, 0] / top - 0.09) * 0.92, 0, 1) ** 0.82
    line[:, 0] = np.convolve(line[:, 0], [0.14, 0.68, 0.18], "same")
    line[:, 1] = np.convolve(line[:, 1], [0.18, 0.56, 0.26], "same")
    return line


@lru_cache(2)
def make_lips(guide=False):
    channels = {k: np.zeros((round(LENGTH * FPS) + 12, 2)) for k in set(SPEAKERS.values())}
    for role, t, x, rate in takes(GUIDE if guide else SCRIPT):
        line = mouth_shapes(x, rate)
        base = round(t * FPS) - 1
        channels[SPEAKERS[role]][base : base + len(line)] = line
    return channels


# Body poses and camera moves can be re-used in a reverse angle. The voice
# always belongs to the time of the cut, independent of the chosen pose.
_movie_time = ContextVar("movie_time", default=(None, False))


@contextmanager
def film_clock(t, *, guide=False):
    key = _movie_time.set((t, guide))
    try:
        yield
    finally:
        _movie_time.reset(key)


def voice(role, t):
    current, guide = _movie_time.get()
    if current is not None:
        t = current
    return make_lips(guide)[SPEAKERS[role]][min(round(LENGTH * FPS), max(0, round(t * FPS)))]


def save_metadata(name, data):
    # Repacking a second resolution must not reset a developer watching the local cut.
    dest = ROOT / name
    value = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if not dest.is_file() or dest.read_text() != value:
        dest.write_text(value)


def transcript():
    action = {
        0.18: "Yesterday. At Northstar’s emergency housing desk, Maya reads the AI’s reply and presses Enter.",
        2.30: "Three addresses light up on the city map. Maya has sent them to Nadia.",
        7.68: "Tonight at North Pier. Rain drips from Sami’s red shoes. His mother Nadia holds his sleeping sister Noor.",
        13.39: "A phone buzzes. Nadia brings it to her ear. Maya is calling from the night shift at Northstar.",
        17.92: "In Nadia’s memory, a paper boat floats past the kitchen table in their flooded home.",
        24.65: "Maya speaks to Northstar AI. It searches the city’s shelter records.",
        29.49: "The 19:42 room list shows Harbor House, Room 6. Available.",
        33.97: "A second record opens. At 19:46 the night desk put the room on hold. The field marked “Held for” is blank.",
        40.08: "Brakes hiss. The last number 12 bus pulls into North Pier and the driver opens the doors.",
        42.40: "Nadia tucks the blanket around Noor, who is still fast asleep.",
        46.29: "In Maya’s headset, Northstar AI reads its suggested reply. On her screen the draft is marked “Not sent.”",
        50.16: "Her finger stops above the Enter key. Sami looks up at his mother. His feet stop swinging.",
        54.66: "Maya calls Evan, the engineer on duty. A phone vibrates beside a Northstar badge.",
        ON_CALL
        + 0.74: "Thirteen seconds earlier. Rain streaks the windows at Northstar. You play Evan, the engineer on call. Mark, the night supervisor, walks over. At his desk in a faded hoodie, Evan circles a question mark in his notebook. He looks up at Mark, brown curls falling over his round glasses.",
        ON_CALL
        + 11.09: "Evan rests his chin on his knuckles and smiles. He lowers the pencil. His phone lights up. It’s Maya from the placement desk.",
        ON_CALL + 17.06: "Evan presses a finger to his earbud.",
        ON_CALL
        + 22.70: "The case arrives on Evan’s screen. Two entries for Room 6 and the reply Maya never sent. Two times reflect in the lenses of his glasses.",
        ON_CALL + 30.93: "Evan looks out over a floor full of caseworkers answering calls.",
        ON_CALL + 36.20: "Evan clicks “Take case”. The screen now reads “Evan (you)”.",
        ON_CALL
        + 39.60: "A second family line rings. Nadia is still on line one. We are looking through Evan’s eyes.",
    }
    action = {screen_time(at): words for at, words in action.items()}
    action_times = tuple(action)
    rows = []
    for role, t, _, _, words in SCRIPT:
        if t in action:
            rows.append(["", action.pop(t)])
        rows.append([SPEAKERS[role], words.replace("\n", " ")])
    assert not action
    save_metadata("transcript.json", rows)
    chapters = [{"title": title, "start": start, "end": end} for title, start, end in CHAPTERS]
    for chapter in chapters:
        chapter["row"] = sum(1 for _, t, *_ in SCRIPT if t < chapter["start"]) + sum(
            1 for t in action_times if t < chapter["start"]
        )
    save_metadata("chapters.json", chapters)


if __name__ == "__main__":
    captions(CACHE)
    transcript()
