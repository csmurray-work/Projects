import json
import unittest
from pathlib import Path
from coverage_report import species_names, summarize, select

DATA = Path(__file__).parent / "examples"


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.graph = json.loads((DATA / "network.json").read_text())
        self.labels = species_names(DATA / "map.xml")

    def test_boundary_and_unique_hops(self):
        self.assertEqual(summarize(self.graph, self.labels, ["SEED"], 700),
                         [("SEED", 700, 1, 2, 1, 50.0), ("SEED", 700, 2, 2, 2, 100.0)])

    def test_empty_denominator(self):
        for row in summarize(self.graph, self.labels, ["SEED"], 999):
            self.assertEqual(row[3:], (0, 0, ""))

    def test_filtered_parent_does_not_contribute(self):
        rows = summarize(self.graph, self.labels, ["SEED"], 900)
        self.assertEqual(rows[1][3:], (1, 1, 100.0))

    def test_unknown_seed(self):
        with self.assertRaisesRegex(ValueError, "Missing seed"):
            summarize(self.graph, self.labels, ["SEED", "ABSENT"], 700)

    def test_missing_parent(self):
        del self.graph[0]["SEED"]["second_layer"]["A"]
        with self.assertRaisesRegex(ValueError, "Missing neighborhood"):
            summarize(self.graph, self.labels, ["SEED"], 700)

    def test_duplicate_seed(self):
        with self.assertRaisesRegex(ValueError, "Duplicate seed"):
            summarize(self.graph * 2, self.labels, ["SEED"], 700)

    def test_bad_score(self):
        for score in [-1, True, "950", 1001]:
            with self.assertRaises(ValueError):
                select({"A": score}, 700)
