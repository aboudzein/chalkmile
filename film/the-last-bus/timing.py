"""Edit the pauses between lines without stretching anyone's voice.

The scene drawings, score and sound cues share one clock. Each pair below is
a cue in seconds and the cumulative extra frames by that point in the film.
Extra frames are drawn in motion between cues. Start each recording on the
new clock, then play the take and its mouth shapes at their natural speed.
"""

import numpy as np

from ink import FPS

# Use the vibration as the shared event when the story rewinds.
NADIA_PICKUP = 13.25
EVAN_RING = 53.11
REPLAY_RING = 11.84

# Yesterday, the pier, and the call from Northstar.
BUS = [
    (0, 0),
    (0.18, 3),
    (2.11, 3),
    (2.38, 6),
    (4.95, 10),
    (7.46, 20),  # Let the question about the six-year-old hang.
    (7.68, 25),
    (8.50, 27),
    (11.20, 32),
    (12.51, 33),
    (13.39, 33),
    (14.22, 34),
    (16.16, 36),
    (17.92, 40),
    (21.60, 47),
    (23.20, 54),
    (24.65, 58),
    (28.03, 59),
    (29.17, 65),
    (29.49, 70),  # Read the room listing before Maya responds.
    (31.69, 72),
    (32.95, 76),
    (33.97, 80),
    (36.74, 90),  # The night desk left "Held for" blank.
    (38.81, 96),
    (40.08, 98),
    (42.40, 100),
    (44.08, 105),
    (45.96, 113),
    (48.47, 114),
    (49.29, 121),
    (50.16, 126),  # The finger stops. Sami speaks over the cut.
    (51.74, 127),
    (EVAN_RING, 140),
    (54.66, 140),
    (55.57, 142),
    (57.87, 148),
    (59.18, 150),
    (61.50, 156),
]

# Evan's shift. Local time starts again at the cut to the office.
OFFICE = [
    (0, 0),
    (0.74, 2),
    (1.65, 3),
    (2.68, 4),
    (3.85, 9),
    (5.84, 12),
    (6.55, 14),
    (9.24, 15),
    (11.09, 21),
    (REPLAY_RING, 26),  # Same phone call, thirteen seconds after the rewind.
    (12.82, 27),
    (14.01, 33),
    (17.06, 43),
    (18.02, 45),
    (19.14, 49),
    (20.79, 54),
    (22.55, 58),
    (22.89, 58),  # Finish opening the file at full speed.
    (24.42, 81),  # Give the viewer first sight of both timestamps.
    (25.90, 87),
    (27.29, 96),
    (28.59, 99),
    (30.93, 109),
    (32.21, 119),  # Stay on the room after "All of them."
    (33.83, 122),
    (35.28, 125),
    (36.20, 135),
    (36.73, 135),  # Keep the click and the change of button together.
    (37.18, 138),
    (38.59, 138),
    (39.60, 143),
    (41.74, 148),
    (43.39, 155),
    (45.73, 161),
    (46.76, 168),  # Hold the live call before the fade.
    (47.00, 168),
]

ON_CALL, _bus_frames = BUS[-1]
END = ON_CALL + OFFICE[-1][0]
_points = BUS + [(ON_CALL + at, _bus_frames + frames) for at, frames in OFFICE[1:]]
_cues = np.array([at for at, _ in _points])
_screen = np.array([at + frames / FPS for at, frames in _points])


def screen_time(cue):
    """Convert a drawing or sound cue to elapsed seconds in the exported reel."""
    return float(np.interp(cue, _cues, _screen))


def cue_time(seconds):
    """Sample the live animation or an audio envelope at playback time."""
    return np.interp(seconds, _screen, _cues)
