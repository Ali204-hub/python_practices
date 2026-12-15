"""Unit tests for iterative ternary search."""

import unittest

from algorithms.ternary_search import ternary_search


class TestTernarySearch(unittest.TestCase):
    def test_finds_middle_values(self) -> None:
        values = [3, 8, 12, 17, 23, 31, 42, 56, 68]
        index = ternary_search(values, 23)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 23)  # type: ignore[index]

    def test_finds_first_and_last_values(self) -> None:
        values = [2, 4, 6, 8, 10]
        self.assertEqual(ternary_search(values, 2), 0)
        self.assertEqual(ternary_search(values, 10), 4)

    def test_handles_empty_list(self) -> None:
        self.assertIsNone(ternary_search([], 5))

    def test_handles_single_item_list(self) -> None:
        self.assertEqual(ternary_search([7], 7), 0)
        self.assertIsNone(ternary_search([7], 3))

    def test_returns_none_for_missing_target(self) -> None:
        self.assertIsNone(ternary_search([1, 4, 7, 10, 13], 8))

    def test_returns_none_outside_range(self) -> None:
        values = [10, 20, 30, 40]
        self.assertIsNone(ternary_search(values, 1))
        self.assertIsNone(ternary_search(values, 50))

    def test_supports_negative_values(self) -> None:
        values = [-20, -10, -5, 0, 5, 10]
        self.assertEqual(ternary_search(values, -10), 1)

    def test_handles_duplicate_values(self) -> None:
        values = [1, 2, 2, 2, 3, 4]
        index = ternary_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)  # type: ignore[index]


if __name__ == "__main__":
    unittest.main()
