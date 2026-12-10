"""Unit tests for weighted interval scheduling."""

import unittest

from algorithms.weighted_interval_scheduling import weighted_interval_scheduling


class TestWeightedIntervalScheduling(unittest.TestCase):
    def test_selects_maximum_profit_compatible_jobs(self) -> None:
        jobs = [
            (1, 3, 5),
            (2, 5, 6),
            (4, 6, 5),
            (6, 7, 4),
            (5, 8, 11),
            (7, 9, 2),
        ]
        profit, selected = weighted_interval_scheduling(jobs)
        self.assertEqual(profit, 17)
        self.assertEqual(selected, [(2, 5, 6), (5, 8, 11)])

    def test_jobs_touching_at_endpoints_are_compatible(self) -> None:
        jobs = [(1, 2, 3), (2, 3, 4), (3, 4, 5)]
        self.assertEqual(weighted_interval_scheduling(jobs),
                         (12, jobs))

    def test_skips_negative_profit_jobs(self) -> None:
        self.assertEqual(weighted_interval_scheduling([(1, 4, -5)]), (0, []))

    def test_handles_empty_input(self) -> None:
        self.assertEqual(weighted_interval_scheduling([]), (0, []))

    def test_selects_one_of_overlapping_jobs(self) -> None:
        self.assertEqual(
            weighted_interval_scheduling([(1, 5, 8), (2, 4, 7)]),
            (8, [(1, 5, 8)]),
        )

    def test_returns_jobs_in_chronological_order(self) -> None:
        jobs = [(5, 7, 8), (1, 2, 4), (2, 4, 5)]
        profit, selected = weighted_interval_scheduling(jobs)
        self.assertEqual(profit, 17)
        self.assertEqual(selected, [(1, 2, 4), (2, 4, 5), (5, 7, 8)])

    def test_does_not_modify_input(self) -> None:
        jobs = [(3, 5, 7), (1, 2, 4)]
        original = jobs.copy()
        weighted_interval_scheduling(jobs)
        self.assertEqual(jobs, original)

    def test_rejects_invalid_jobs(self) -> None:
        invalid_jobs = [
            [(1, 2)],
            [(3, 2, 5)],
            [(1, 2, True)],
            [(1, 2, float("inf"))],
            [("start", 2, 3)],
        ]
        for jobs in invalid_jobs:
            with self.subTest(jobs=jobs):
                with self.assertRaises(ValueError):
                    weighted_interval_scheduling(jobs)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
