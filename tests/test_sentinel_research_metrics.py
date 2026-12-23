"""Unit tests for Sentinel calibrated-uncertainty/domain-shift utilities."""
import unittest

from sentinel_perception.research_metrics import (
    expected_calibration_error,
    fit_temperature,
    leave_one_environment_out,
    multiclass_brier_score,
    risk_coverage_curve,
    softmax,
)


class ResearchMetricsTests(unittest.TestCase):
    def test_temperature_scaling_reduces_overconfidence_nll(self):
        logits = [[8.0, 0.0], [0.0, 8.0], [6.0, 0.0], [0.0, 6.0]]
        labels = [0, 1, 1, 0]
        temperature = fit_temperature(logits, labels)
        self.assertGreater(temperature, 1.0)
        before = sum(-__import__("math").log(softmax(x)[y]) for x, y in zip(logits, labels))
        after = sum(-__import__("math").log(softmax(x, temperature)[y]) for x, y in zip(logits, labels))
        self.assertLess(after, before)

    def test_calibration_metrics_and_risk_coverage(self):
        probs = [[0.9, 0.1], [0.6, 0.4], [0.2, 0.8]]
        labels = [0, 1, 1]
        self.assertGreaterEqual(expected_calibration_error(probs, labels), 0.0)
        self.assertGreaterEqual(multiclass_brier_score(probs, labels), 0.0)
        curve = risk_coverage_curve(probs, labels)
        self.assertEqual(len(curve), 3)
        self.assertEqual(curve[-1]["coverage"], 1.0)
        self.assertAlmostEqual(curve[-1]["risk"], 1 / 3)

    def test_leave_one_environment_out_has_no_environment_overlap(self):
        records = [
            {"environment_id": "forest", "source_group_id": "route-a"},
            {"environment_id": "forest", "source_group_id": "route-b"},
            {"environment_id": "gravel", "source_group_id": "route-c"},
            {"environment_id": "gravel", "source_group_id": "route-d"},
        ]
        folds = leave_one_environment_out(records)
        self.assertEqual(len(folds), 2)
        for fold in folds:
            held = fold["held_out_environment"]
            self.assertTrue(all(records[i]["environment_id"] == held for i in fold["test_indices"]))
            self.assertTrue(all(records[i]["environment_id"] != held for i in fold["train_indices"]))

    def test_rejects_source_group_leakage_across_environments(self):
        records = [
            {"environment_id": "forest", "source_group_id": "same-route"},
            {"environment_id": "gravel", "source_group_id": "same-route"},
        ]
        with self.assertRaisesRegex(ValueError, "span multiple environments"):
            leave_one_environment_out(records)

    def test_rejects_single_environment(self):
        with self.assertRaisesRegex(ValueError, "at least two"):
            leave_one_environment_out([
                {"environment_id": "forest", "source_group_id": "route-a"}
            ])


if __name__ == "__main__":
    unittest.main()
