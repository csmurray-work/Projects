"""Run with python test_survival.py after downloading both CSVs."""
import csv
from pathlib import Path
import unittest

from survival_analysis import estimate, logrank, main


class SurvivalTests(unittest.TestCase):
    def test_tied_event_and_censor(self):
        _, median, rows = estimate([(2, 1), (2, 0), (4, 1)])
        self.assertEqual(median, 4)
        self.assertAlmostEqual(rows[0][2], 2 / 3)

    def test_no_events(self):
        _, median, rows = estimate([(1, 0), (3, 0)])
        self.assertIsNone(median)
        self.assertEqual(rows[-1][2], 1)

    def test_source_guard(self):
        with self.assertRaisesRegex(ValueError, "Unexpected source version"):
            main(Path("landmarks.csv"))

    def test_trial_and_sas_export(self):
        with open("veteran.csv", newline="") as file:
            data = list(csv.DictReader(file))
        with open("landmarks.csv", newline="") as file:
            export = list(csv.DictReader(file))
        expected = {(arm, day) for arm in (1, 2) for day in (30, 90, 180, 365)}
        self.assertCountEqual([(int(r["arm"]), int(r["day"])) for r in export], expected)
        samples = []
        for arm, size, median in [(1, 69, 103), (2, 68, 52)]:
            records = [(int(r["time"]), int(r["status"])) for r in data
                       if int(r["trt"]) == arm]
            sample, observed, curve = estimate(records)
            samples.append(sample)
            self.assertEqual((len(records), sum(e for _, e in records), observed),
                             (size, 64, median))
            for row in export:
                if int(row["arm"]) != arm:
                    continue
                day = int(row["day"])
                risk = sum(t >= day for t, _ in records)
                probability = next((s for t, _, s in reversed(curve) if t <= day), 1)
                self.assertEqual(risk, int(row["at_risk"]))
                self.assertAlmostEqual(probability, float(row["estimate"]), delta=1e-9)
        self.assertAlmostEqual(logrank(*samples).pvalue, 0.92772723334, places=9)


if __name__ == "__main__":
    unittest.main()
