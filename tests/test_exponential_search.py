"""Unit tests for exponential search."""

import unittest

from algorithms.exponential_search import exponential_search


class TestExponentialSearch(unittest.TestCase):
    def test_finds_first_item(self) -> None:
        self.assertEqual(exponential_search([2, 4, 6, 8], 2), 0)

    def test_finds_item_inside_sequence(self) -> None:
        values = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
        index = exponential_search(values, 23)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 23)  # type: ignore[index]

    def test_finds_last_item(self) -> None:
        self.assertEqual(exponential_search([1, 3, 5, 7, 9], 9), 4)

    def test_handles_single_item(self) -> None:
        self.assertEqual(exponential_search([7], 7), 0)

    def test_returns_none_for_empty_list(self) -> None:
        self.assertIsNone(exponential_search([], 1))

    def test_returns_none_when_target_is_missing(self) -> None:
        self.assertIsNone(exponential_search([1, 3, 5, 7], 4))

    def test_returns_none_above_largest_item(self) -> None:
        self.assertIsNone(exponential_search([1, 3, 5, 7], 10))

    def test_supports_negative_values(self) -> None:
        self.assertEqual(exponential_search([-8, -4, -1, 3], -4), 1)

    def test_duplicate_values(self) -> None:
        values = [1, 2, 2, 2, 5]
        index = exponential_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)  # type: ignore[index]


if __name__ == "__main__":
    unittest.main()
