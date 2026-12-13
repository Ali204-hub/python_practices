"""Unit tests for radix sort."""

import unittest

from algorithms.radix_sort import radix_sort


class TestRadixSort(unittest.TestCase):
    def test_sorts_positive_integers(self) -> None:
        self.assertEqual(radix_sort([170, 45, 75, 90, 802, 24, 2, 66]), [2, 24, 45, 66, 75, 90, 170, 802])

    def test_sorts_negative_and_positive_integers(self) -> None:
        self.assertEqual(radix_sort([170, -45, 75, -90, 802, 24, 2, 66]), [-90, -45, 2, 24, 66, 75, 170, 802])

    def test_handles_empty_list(self) -> None:
        self.assertEqual(radix_sort([]), [])

    def test_handles_single_value(self) -> None:
        self.assertEqual(radix_sort([7]), [7])

    def test_handles_zero_values(self) -> None:
        self.assertEqual(radix_sort([0, 0, 0]), [0, 0, 0])

    def test_handles_duplicates(self) -> None:
        self.assertEqual(radix_sort([5, -2, 5, -2, 0]), [-2, -2, 0, 5, 5])

    def test_handles_large_integer_digits(self) -> None:
        self.assertEqual(radix_sort([100000, 9, 999, 10, 1]), [1, 9, 10, 999, 100000])

    def test_does_not_modify_original_list(self) -> None:
        values = [4, -1, 3, 0]
        radix_sort(values)
        self.assertEqual(values, [4, -1, 3, 0])


if __name__ == "__main__":
    unittest.main()
