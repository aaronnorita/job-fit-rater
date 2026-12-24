import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "skill"))

from scoring import fit_score, reach_flag, score, verdict  # noqa: E402


class TestScoring(unittest.TestCase):
    def test_fit_weights(self):
        self.assertAlmostEqual(fit_score(75, 80, 70, 75), 75.25)

    def test_worked_example(self):
        # Matches examples/worked_example.md
        r = score(skill=75, interest=80, experience=70, trajectory=75,
                  earning=70, wlb=80, prestige=60)
        self.assertEqual(r.weights_used, "default")
        self.assertAlmostEqual(r.composite, 72.9, delta=0.05)
        self.assertEqual(r.verdict, "Apply if Aligned")
        self.assertTrue(r.reach)

    def test_high_fit_weight_shift(self):
        r = score(skill=90, interest=85, experience=80, trajectory=80,
                  earning=70, wlb=70, prestige=60)
        self.assertEqual(r.weights_used, "high-fit")
        self.assertAlmostEqual(r.composite, 76.4, delta=0.06)
        self.assertEqual(r.verdict, "Strong Apply")

    def test_fit_just_below_threshold_uses_default(self):
        r = score(skill=80, interest=80, experience=80, trajectory=79,
                  earning=50, wlb=50, prestige=50)
        self.assertEqual(r.weights_used, "default")

    def test_verdict_tiers(self):
        self.assertEqual(verdict(75), "Strong Apply")
        self.assertEqual(verdict(74.9), "Apply if Aligned")
        self.assertEqual(verdict(60), "Apply if Aligned")
        self.assertEqual(verdict(59.9), "Apply if Aligned (one-liner)")
        self.assertEqual(verdict(55), "Apply if Aligned (one-liner)")
        self.assertEqual(verdict(54.9), "Skip")

    def test_reach_requires_closeable_gap(self):
        self.assertTrue(reach_flag(interest=80, skill=60, experience=90))
        self.assertTrue(reach_flag(interest=75, skill=90, experience=74))
        # Genuine mismatch: below 50 is never Reach
        self.assertFalse(reach_flag(interest=95, skill=45, experience=90))
        # Not a gap at all
        self.assertFalse(reach_flag(interest=95, skill=80, experience=80))
        # Interest too low
        self.assertFalse(reach_flag(interest=70, skill=60, experience=60))


if __name__ == "__main__":
    unittest.main()
