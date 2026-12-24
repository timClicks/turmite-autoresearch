"""Offline regression cases for the shared RL highway certificate format."""
import json
import unittest
from pathlib import Path

from check_rl_certificate import PERIOD, check, point
from hwy import run

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
BLANK = dict(ant=[0, 0], heading=0, black=[], T=9977, shift=[-2, -2])


class Certificates(unittest.TestCase):
    def test_published_onsets(self):
        samples = json.loads((FIXTURES / "samples.json").read_text())
        self.assertEqual(len(samples), 9)
        for sample in samples:
            with self.subTest(name=sample["name"]):
                cert = sample["certificate"]
                t = cert["T"]
                self.assertEqual(check(cert), (t - 1, t))
                self.assertEqual(check(dict(cert, T=t + PERIOD + 1)), (t - 1, t))

    def test_blank_and_rotated_translation(self):
        self.assertEqual(check(BLANK), (9976, 9977))
        east = dict(BLANK, ant=[7, -9], heading=1, shift=[-2, 2], T=10000)
        self.assertEqual(check(east), (9976, 9977))
        for change in (dict(T=9976), dict(shift=[-2, 2]), dict(T=0)):
            with self.assertRaises(ValueError):
                check(dict(BLANK, **change))

    def test_distant_obstacle(self):
        # Modify a read ten periods ahead. Even the first translated period
        # still agrees, so rejection must come from the all-future check.
        _, (x, y, _), _ = run("RL", {}, (0, 0, 0), BLANK["T"])
        obstacle = [x - 20, -y - 20]
        with self.assertRaisesRegex(ValueError, "future reads"):
            check(dict(BLANK, black=[obstacle]))

    def test_bad_inputs(self):
        for change in (dict(T=True), dict(T=-1), dict(heading=4), dict(heading=False),
                       dict(ant=[0.0, 0]), dict(shift=[0, 0]), dict(black=[[0, 0]] * 2)):
            with self.assertRaises(ValueError):
                check(dict(BLANK, **change))

    def test_cai_spiral_prefix(self):
        seed = json.loads((FIXTURES / "seed.json").read_text())
        board = {point(p): 1 for p in seed["black"]}
        self.assertEqual(len(board), 12)
        pose = (*point(seed["pos"]), seed["heading"])
        for x, steps in [(33, 17393), (37, 4536), (41, 5048)]:
            board, pose, _ = run("RL", board, pose, steps)
            self.assertEqual(pose, (x, -4, 1))
        with self.assertRaises(ValueError):
            check(dict(seed, ant=seed["pos"], T=seed["steps"], shift=[-2, -2]))


if __name__ == "__main__":
    unittest.main()
