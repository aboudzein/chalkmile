"""Offline continuity checks for the film, with no browser or speech model."""

from itertools import pairwise
from math import dist, isfinite
from unittest import TestCase, main
from unittest.mock import patch

import people
from cut import SHOTS, mother
from dialogue import BREAK, CHAPTERS, LENGTH, SCRIPT, caption_cues, film_clock, takes, voice
from ink import FPS, canvas
from lead import EARBUD, listening_pose
from sketchbook import mark, pencil_pose
from timing import BUS, OFFICE, ON_CALL, REPLAY_RING, cue_time, screen_time


class PhoneContinuity(TestCase):
    @classmethod
    def setUpClass(cls):
        # Sample the actual performance, including off-camera time. Catch the
        # positions just before drawing the arm, after speech and head motion.
        cls.surface = canvas(64)
        cls.poses = []
        with patch.object(people, "phone_arm", cls.poses.append):
            for i in range(round(LENGTH * FPS)):
                mother(i / FPS)

    def test_hand_stays_on_case_and_arm_is_reachable(self):
        self.assertEqual(len(self.poses), round(LENGTH * FPS))
        for p in self.poses:
            self.assertTrue(all(isfinite(x) for x in (*p.wrist, *p.elbow, *p.ear, *p.receiver)), p.time)
            handle = p.on_case(-124 + 3 * p.grip, 268 - 4 * p.grip)
            self.assertLess(dist(handle, p.wrist), 1e-6, p.time)
            # In projection both bones can shorten, but neither can stretch.
            self.assertLessEqual(dist(p.elbow, p.shoulder), 442.001, p.time)
            self.assertLessEqual(dist(p.elbow, p.wrist), 455.001, p.time)

    def test_lift_and_contact(self):
        before = self.poses[round(9.75 * FPS)]
        self.assertGreater(before.receiver[1] - before.ear[1], 180)
        for p, q in zip(self.poses, self.poses[1:]):
            # Catch one-frame snaps in the pickup, or after a camera cut.
            for point in ("elbow", "wrist", "receiver"):
                self.assertLess(dist(getattr(p, point), getattr(q, point)), 30, p.time)
            if p.time >= 10.8:
                self.assertEqual(p.contact, 1, p.time)
                self.assertLess(dist(p.receiver, p.ear), 11, p.time)


class EngineerContinuity(TestCase):
    def test_graphite_follows_the_tip_until_the_circle_is_complete(self):
        previous = 0
        for frame in range(round(2.68 * FPS), round(3.67 * FPS)):
            progress, lift, tip = pencil_pose(frame / FPS)
            self.assertGreaterEqual(progress, previous)
            if lift:
                self.assertEqual(progress, 1)
            else:
                self.assertLess(dist(tip, mark(progress)), 1e-6)
            previous = progress
        self.assertEqual(previous, 1)
        self.assertGreater(dist(tip, mark(1)), 100)

    def test_fingertip_stays_on_the_earbud_while_he_says_hold_on(self):
        poses = [listening_pose(i / FPS) for i in range(round(15.7 * FPS), round(18.37 * FPS))]
        for (_, previous), (_, current) in pairwise(poses):
            self.assertLess(dist(previous, current), 47)
        for t in (16.5, 17.06, 17.4):
            reach, tip = listening_pose(t)
            self.assertEqual(reach, 1)
            self.assertLess(dist(tip, EARBUD), 20)
        for reach, tip in (poses[0], poses[-1]):
            self.assertEqual(reach, 0)
            self.assertGreater(tip[1], 700)


class EditContinuity(TestCase):
    def test_every_frame_advances_and_shot_cues_round_trip(self):
        for reel in (BUS, OFFICE):
            self.assertEqual(reel[0], (0, 0))
            for (at, before), (until, after) in pairwise(reel):
                self.assertGreater(until, at)
                self.assertGreaterEqual(after, before)
        for t, _ in SHOTS:
            self.assertAlmostEqual(screen_time(cue_time(t)), t)
        previous = -1
        for f in range(round(LENGTH * FPS)):
            t = cue_time(f / FPS)
            self.assertGreater(t, previous)
            previous = t

    def test_pauses_leave_room_for_the_recordings_and_the_two_records(self):
        for (_, at, a, b, line), (_, following, *_) in pairwise(SCRIPT):
            self.assertLessEqual(at + b - a, following, line)
        self.assertEqual(round(screen_time(ON_CALL + REPLAY_RING) - BREAK), 13)
        cues = {line: (a, b) for a, b, line in caption_cues()}
        case = cues["Maya: It’s on your screen now."][1]
        answer = cues["Evan: Four minutes apart."][0]
        self.assertGreaterEqual(answer - case, 1.0)
        self.assertTrue(screen_time(ON_CALL + 22.89) < case < answer < screen_time(ON_CALL + 25.14))

    def test_splice_and_captions_are_wholly_inside_each_film(self):
        starts = [start for start, _ in SHOTS]
        self.assertEqual(starts, sorted(set(starts)))
        self.assertEqual(CHAPTERS[0][2], CHAPTERS[1][1])
        self.assertEqual(CHAPTERS[-1][2], LENGTH)
        cues = caption_cues()
        for title, start, end in CHAPTERS:
            self.assertIn(start, starts)
            self.assertEqual(start * FPS, round(start * FPS))
            own = [(a, b) for a, b, _ in cues if start <= a < end]
            self.assertTrue(own, title)
            self.assertTrue(all(start <= a < b <= end for a, b in own), title)
        self.assertEqual(sum(1 for _ in takes()), len(SCRIPT))

    def test_voice_follows_the_edit_even_on_a_reused_pose(self):
        # Evan's first line comes from a different recording than his question.
        for at, until in [(3.85, 5.81), (24.42, 25.9), (25.9, 27.14)]:
            opened = []
            start = screen_time(ON_CALL + at)
            # The performance runs at the recorded rate, even during a slower camera move.
            for f in range(round(start * FPS), round((start + until - at) * FPS)):
                with film_clock(f / FPS):
                    opened.append(voice("evan", 8.83)[0])
                    self.assertLess(voice("mark", 0.99)[0], 0.05)
            self.assertGreater(max(opened), 0.42)

    def test_guide_and_film_do_not_share_a_lip_clock(self):
        with film_clock(screen_time(ON_CALL + 4.12)):
            before = tuple(voice("evan", 0))
            with film_clock(32, guide=True):
                self.assertEqual(voice("evan", 0)[0], 0)
            self.assertEqual(tuple(voice("evan", 22)), before)


if __name__ == "__main__":
    main()
