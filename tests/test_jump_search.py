"""Unit tests for jump search."""

import unittest

from algorithms.jump_search import jump_search


class TestJumpSearch(unittest.TestCase):
    def test_finds_value_in_middle(self) -> None:
        values = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
        index = jump_search(values, 23)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 23)  # type: ignore[index]

    def test_finds_first_and_last_values(self) -> None:
        values = [1, 4, 7, 10, 13, 16, 19]
        self.assertEqual(jump_search(values, 1), 0)
        self.assertEqual(jump_search(values, 19), 6)

    def test_returns_none_for_missing_value(self) -> None:
        self.assertIsNone(jump_search([1, 4, 7, 10, 13], 8))

    def test_returns_none_below_and_above_range(self) -> None:
        values = [3, 6, 9, 12]
        self.assertIsNone(jump_search(values, 1))
        self.assertIsNone(jump_search(values, 15))

    def test_handles_empty_list(self) -> None:
        self.assertIsNone(jump_search([], 5))

    def test_handles_single_item_list(self) -> None:
        self.assertEqual(jump_search([7], 7), 0)
        self.assertIsNone(jump_search([7], 2))

    def test_supports_negative_values(self) -> None:
        values = [-12, -8, -3, 0, 4, 9]
        self.assertEqual(jump_search(values, -8), 1)

    def test_handles_duplicate_values(self) -> None:
        values = [1, 2, 2, 2, 5, 8]
        index = jump_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)  # type: ignore[index]


if __name__ == "__main__":
    unittest.main()
