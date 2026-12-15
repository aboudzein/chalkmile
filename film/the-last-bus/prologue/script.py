"""Sound edit for Play It Twice. All times are seconds from the start of the prologue."""

import json
from functools import lru_cache
from pathlib import Path

import numpy as np
import soundfile as sf

from dialogue import mouth_shapes, timecode
from ink import CACHE, FPS

ROOT = Path(__file__).resolve().parent
WORK = CACHE / "prologue"
WORK.mkdir(parents=True, exist_ok=True)
TITLE = "Play It Twice"
LENGTH = 96.5

# File, entry, source in and out, subtitle. Evan's memories are his own voice,
# not dialogue for the boy. Hold back the second voice until the cut to the office.
LINES = [
    ("dad", 1.97, 0.025, 3.62, "Hey, Evan. What do you do when you hit a wrong note?"),
    ("young", 5.79, 0, 0.95, "Quit?"),
    ("dad", 6.87, 4.44, 6.28, "No, you play it again."),
    ("dad", 9.91, 6.79, 8.11, "Now it’s jazz."),
    ("dad", 11.34, 20.32, 21.97, "[Dad chuckles]"),
    ("keys", 13.07, 0.03, 2.01, "My dad tuned pianos for a living."),
    ("keys", 15.28, 2.30, 3.99, "I was a keyboard guy too."),
    ("keys", 17.22, 4.11, 5.19, "Different kind."),
    ("keys", 18.72, 5.48, 8.08, "I was twelve when I built my first website."),
    ("keys", 21.47, 8.12, 10.24, "One page, for our school concert."),
    ("young", 23.86, 1.29, 3.85, "Dad, look! I made you a map."),
    ("young", 26.52, 3.94, 5.49, "Take the ramp by the gym."),
    ("young", 28.19, 5.69, 8.11, "See? No stairs."),
    ("young", 30.75, 8.18, 10.26, "I saved you the front row."),
    ("young", 43.85, 10.44, 11.47, "Dad?"),
    ("young", 45.32, 11.48, 13.64, "You promised you’d be there."),
    ("dad", 47.78, 8.63, 10.49, "I was here, buddy."),
    ("dad", 49.68, 10.50, 12.30, "They lock this door at six."),
    ("young", 51.83, 14.06, 16.48, "But the website said it was open."),
    ("young", 54.84, 16.63, 18.74, "I said it was open."),
    ("dad", 57.37, 13.73, 16.55, "Hey. You wanna know my favorite part?"),
    ("young", 60.37, 18.79, 20.19, "You heard me?"),
    ("dad", 62.03, 17.91, 20.28, "You played that wrong note twice."),
    ("young", 64.67, 20.24, 21.92, "That was jazz, Dad."),
    ("dad", 66.49, 12.43, 13.72, "[Dad laughs softly]"),
    ("dad", 67.81, 22.83, 24.16, "I know."),
    ("winter", 69.85, 0.09, 2.80, "It took me three minutes to fix the website."),
    ("winter", 72.94, 2.89, 5.73, "Took me the rest of the winter to get that door open."),
    ("mark", 79.70, 0.15, 2.12, "Evan. First night on call."),
    ("mark", 82.03, 2.25, 5.29, "If Northstar goes down, this wakes up the whole team."),
    ("evan", 85.62, 0.015, 1.98, "And if all the lights stay green…"),
    ("evan", 87.65, 1.98, 4.04, "and we send a family to a locked door?"),
    ("mark", 90.16, 5.30, 6.61, "Who do you want me to call?"),
    ("evan", 92.12, 4.11, 4.94, "Call me."),
]
NAMES = {
    "dad": "Dad",
    "young": "Young Evan",
    "keys": "Evan",
    "winter": "Evan",
    "mark": "Mark",
    "evan": "Evan",
}
SOUNDS = [
    (0.09, 1.91, "[A piano phrase stumbles.]"),
    (8.74, 9.85, "[He repeats the note.]"),
    (33.21, 36.59, "[Evan plays the same tune onstage.]"),
    (39.72, 41.79, "[The wrong note, twice.]"),
    (41.93, 43.62, "[Applause, muffled through a door.]"),
    (76.28, 79.38, "[The tune resolves. Applause.]"),
    (93.12, 96.15, "[Two piano notes.]"),
]
# The words in the descriptive transcript only reveal a detail as it appears.
ACTION = [
    (
        0,
        "At home, a boy with brown curls and tape on his round glasses hits a wrong note and stops playing. His father is beside him.",
    ),
    (8.74, "Evan tries the same note again. His dad fits a chord underneath it."),
    (11.34, "Dad chuckles. Evan grins up at him."),
    (13.02, "Dad’s tuning tools sit on the piano. The keys give way to a computer keyboard."),
    (
        23.79,
        "Evan shows his dad, who uses a wheelchair, a route he’s drawn to the concert hall. The page says the gym entrance is open.",
    ),
    (30.74, "Evan draws a gold star beside the word DAD on a front-row place card."),
    (
        32.97,
        "At the winter concert, Evan looks up from the piano. In the front row, the card is there. The space beside it is empty.",
    ),
    (39.75, "He hits the wrong note. He hesitates, then plays it again. Applause."),
    (
        42.05,
        "Outside, in the snow, Dad has been listening through the closed gym door. Evan finds him at the top of the ramp, holding a yellow rose.",
    ),
    (49.59, "Evan tries the handle twice. The door won’t budge."),
    (54.72, "Evan looks down. He realizes who made that promise."),
    (56.58, "A tear slips under the rim of his glasses."),
    (66.49, "Dad laughs softly. He puts a hand on Evan’s shoulder. Evan leans in."),
    (69.74, "Evan changes the green OPEN on his map to Locks at 6."),
    (
        72.49,
        "January, February, March. Evan keeps coming back to the school office. The plan fills with volunteers’ names. This time it comes back stamped APPROVED.",
    ),
    (
        75.01,
        "A new sign says the gym will stay open until nine for the spring concert. The door swings open. Dad lifts a yellow rose from the front row. At the piano, Evan beams.",
    ),
    (79.4, "Evan blinks. When he opens his eyes, he’s a grown man wearing the same round glasses."),
    (
        79.58,
        "At Northstar, Mark, the night supervisor, brings Evan the on-call phone. The screen says All systems OK.",
    ),
    (87.69, "For a second, the gym door is reflected in his glasses."),
    (91.53, "Evan picks up the phone."),
    (
        93.25,
        "There’s a little gold star beside his engineer’s badge. Two piano notes. You’re Evan. You’re on call.",
    ),
]


@lru_cache(None)
def recording(name):
    return sf.read(ROOT / "takes" / (name + ".flac"))


def performances():
    for name, t, a, b, _ in LINES:
        x, sr = recording(name)
        assert 0 <= a < b and round(b * sr) <= len(x)
        yield name, t, x[round(a * sr) : round(b * sr)], sr


@lru_cache(1)
def mouths():
    channels = {k: np.zeros((round(LENGTH * FPS) + 1, 2)) for k in ("dad", "young", "evan", "mark")}
    for name, t, x, sr in performances():
        if name not in channels:
            continue
        m = mouth_shapes(x, sr)
        i = round(t * FPS) - 1
        channels[name][i : i + len(m)] = m
    return channels


def lips(name, t):
    return mouths()[name][max(0, min(round(t * FPS), round(LENGTH * FPS)))]


def cues():
    entries = [*SOUNDS]
    for role, t, a, b, line in LINES:
        label = "" if line.startswith("[") else NAMES[role]
        entries.append((t, t + (b - a) + 0.12, (label + ": " if label else "") + line))
    entries.sort()
    return [
        (t, min(end, after - 0.024), line)
        for (t, end, line), after in zip(entries, [x[0] for x in entries[1:]] + [LENGTH], strict=True)
    ]


def captions(path):
    for ext, sep in (("srt", ","), ("vtt", ".")):
        value = "WEBVTT\n\n" if ext == "vtt" else ""
        for i, (start, end, line) in enumerate(cues(), 1):
            pos = ""
            if ext == "vtt" and start in {15.28, 17.22, 21.47, 26.52, 28.19, 69.85, 82.03, 93.12}:
                pos = " line:4%"
            if ext == "vtt":
                pos += " size:88%"
            value += f"{i}\n{timecode(start, sep)} --> {timecode(end, sep)}{pos}\n{line}\n\n"
        (path / ("play-it-twice.en." + ext)).write_text(value)


def transcript():
    rows = [(t, "", line) for t, line in ACTION]
    rows.extend((t, NAMES[role], line) for role, t, _, _, line in LINES if not line.startswith("["))
    data = {
        "title": TITLE,
        "duration": LENGTH,
        "rows": [[role, line] for t, role, line in sorted(rows)],
    }
    dest = ROOT / "transcript.json"
    value = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if not dest.exists() or dest.read_text() != value:
        dest.write_text(value)


if __name__ == "__main__":
    captions(WORK)
    transcript()
