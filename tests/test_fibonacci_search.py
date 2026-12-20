"""Unit tests for Fibonacci search."""

import unittest

from algorithms.fibonacci_search import fibonacci_search


class TestFibonacciSearch(unittest.TestCase):
    def test_finds_middle_value(self) -> None:
        values = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
        index = fibonacci_search(values, 23)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 23)  # type: ignore[index]

    def test_finds_first_and_last_values(self) -> None:
        values = [1, 4, 7, 10, 13, 16, 19]
        self.assertEqual(fibonacci_search(values, 1), 0)
        self.assertEqual(fibonacci_search(values, 19), 6)

    def test_returns_none_for_missing_value(self) -> None:
        self.assertIsNone(fibonacci_search([1, 4, 7, 10, 13], 8))

    def test_returns_none_outside_range(self) -> None:
        values = [3, 6, 9, 12]
        self.assertIsNone(fibonacci_search(values, 1))
        self.assertIsNone(fibonacci_search(values, 15))

    def test_handles_empty_list(self) -> None:
        self.assertIsNone(fibonacci_search([], 5))

    def test_handles_single_item_list(self) -> None:
        self.assertEqual(fibonacci_search([7], 7), 0)
        self.assertIsNone(fibonacci_search([7], 2))

    def test_supports_negative_values(self) -> None:
        values = [-12, -8, -3, 0, 4, 9]
        self.assertEqual(fibonacci_search(values, -8), 1)

    def test_handles_duplicate_values(self) -> None:
        values = [1, 2, 2, 2, 5, 8]
        index = fibonacci_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)  # type: ignore[index]


if __name__ == "__main__":
    unittest.main()
