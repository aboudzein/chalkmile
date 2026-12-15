"""Offline checks for the career prologue. No voice models or media player required."""

from itertools import pairwise
from json import loads
from unittest import TestCase

import numpy as np

from ink import FPS, canvas

from .film import CUTS, SHOTS, frame
from .music import CLOSING, CONCERT, PRACTICE
from .piano import key_x, performance, pressed
from .script import LENGTH, LINES, ROOT, TITLE, cues, mouths, performances


class Edit(TestCase):
    def test_every_cut_draws_at_its_own_start(self):
        self.assertEqual(CUTS[0], 0)
        self.assertEqual(CUTS[-1], LENGTH * FPS)
        self.assertEqual(len(CUTS), len(SHOTS) + 1)
        for i, (a, b) in enumerate(pairwise(CUTS)):
            self.assertGreater(b, a, i)
            # Exercise both sides of every edit, especially at fractional
            # starts, with a fresh surface (no dependency on previous shots).
            for tick in (a, b - 1):
                surface = canvas(196)
                frame(tick / FPS)
                self.assertEqual(surface.makeImageSnapshot().width(), 196)

    def test_captions_follow_the_performances_and_the_complete_transcript(self):
        captions = cues()
        previous = 0
        script = loads((ROOT / "transcript.json").read_text())
        self.assertEqual(script["duration"], LENGTH)
        self.assertEqual(script["title"], TITLE)
        self.assertEqual(
            [line for name, line in script["rows"] if name],
            [text for *_, text in LINES if not text.startswith("[")],
        )
        for start, stop, line in captions:
            self.assertGreaterEqual(start, previous)
            self.assertGreater(stop - start, 0.45)
            self.assertLessEqual(stop, LENGTH)
            previous = stop
        for (_, at, x, sr), (*_, line) in zip(performances(), LINES, strict=True):
            self.assertGreater(len(x), 0.4 * sr)
            self.assertLessEqual(at + len(x) / sr, LENGTH)
            self.assertTrue(any(start == at and s.endswith(line) for start, _, s in captions), line)

    def test_only_the_visible_characters_lip_sync(self):
        parts = mouths()
        self.assertEqual(set(parts), {"evan", "dad", "mark", "young"})
        for name, track in parts.items():
            self.assertEqual(track.shape, (round(FPS * LENGTH) + 1, 2))
            self.assertTrue(np.all(np.isfinite(track)))
            self.assertGreaterEqual(track.min(), 0)
            self.assertLessEqual(track.max(), 1)
            for who, t, a, b, _ in LINES:
                if name != who:
                    continue
                self.assertGreater(track[round(FPS * t) : round(FPS * (t + b - a)), 0].max(), 0.06, who)
        # Young Evan is silent while his older self narrates.
        self.assertEqual(parts["young"][18 * FPS : 23 * FPS, 0].max(), 0)


class Notes(TestCase):
    def test_the_motif_is_the_same_note_both_times(self):
        for passage in (PRACTICE, CONCERT, CLOSING):
            self.assertEqual([note for _, note, _, _ in passage[-2:]], [63, 63])
            self.assertLess(passage[-2][2], passage[-1][0])

    def test_eb_fingertip_contacts_the_black_key_in_both_sequences(self):
        for stage, score in [(False, PRACTICE), (True, CONCERT)]:
            for on, note, off, _ in score[-2:]:
                at = (on + off) / 2
                tips, _, _ = performance(at, stage)
                self.assertAlmostEqual(tips[1][0], key_x(note), places=4)
                self.assertGreater(pressed(at, stage)[note], 0.95)
                self.assertEqual(pressed(off + 0.16, stage).get(note, 0), 0)
            for i in range(round((score[-2][0] - 0.13) * FPS), round(score[-1][2] * FPS)):
                tips, _, _ = performance(i / FPS, stage)
                for (x, _), (next_x, _) in pairwise(tips):
                    self.assertLess(x, next_x)
