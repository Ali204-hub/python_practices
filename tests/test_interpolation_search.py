"""Unit tests for interpolation search."""

import unittest

from algorithms.interpolation_search import interpolation_search


class TestInterpolationSearch(unittest.TestCase):
    def test_finds_middle_value(self) -> None:
        values = [10, 20, 30, 40, 50, 60, 70]
        self.assertEqual(interpolation_search(values, 40), 3)

    def test_finds_first_and_last_values(self) -> None:
        values = [5, 15, 25, 35, 45]
        self.assertEqual(interpolation_search(values, 5), 0)
        self.assertEqual(interpolation_search(values, 45), 4)

    def test_returns_none_for_empty_list(self) -> None:
        self.assertIsNone(interpolation_search([], 10))

    def test_handles_single_item_list(self) -> None:
        self.assertEqual(interpolation_search([8], 8), 0)
        self.assertIsNone(interpolation_search([8], 3))

    def test_handles_all_equal_values(self) -> None:
        self.assertEqual(interpolation_search([4, 4, 4], 4), 0)
        self.assertIsNone(interpolation_search([4, 4, 4], 5))

    def test_returns_none_for_missing_value(self) -> None:
        self.assertIsNone(interpolation_search([10, 20, 30, 40], 25))

    def test_returns_none_outside_range(self) -> None:
        values = [10, 20, 30]
        self.assertIsNone(interpolation_search(values, 1))
        self.assertIsNone(interpolation_search(values, 50))

    def test_supports_negative_values(self) -> None:
        values = [-30, -20, -10, 0, 10]
        self.assertEqual(interpolation_search(values, -20), 1)

    def test_duplicate_target(self) -> None:
        values = [1, 2, 2, 2, 5, 8]
        index = interpolation_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)  # type: ignore[index]


if __name__ == "__main__":
    unittest.main()
