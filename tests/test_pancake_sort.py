"""Unit tests for pancake sort."""

import unittest

from algorithms.pancake_sort import pancake_sort


class TestPancakeSort(unittest.TestCase):
    def test_sorts_unsorted_values(self) -> None:
        self.assertEqual(pancake_sort([3, 6, 1, 8, 2, 5]), [1, 2, 3, 5, 6, 8])

    def test_handles_empty_and_single_item_lists(self) -> None:
        self.assertEqual(pancake_sort([]), [])
        self.assertEqual(pancake_sort([9]), [9])

    def test_handles_negative_values(self) -> None:
        self.assertEqual(pancake_sort([0, -5, 8, -2, 3]), [-5, -2, 0, 3, 8])

    def test_handles_duplicates(self) -> None:
        self.assertEqual(pancake_sort([4, 1, 4, 2, 1]), [1, 1, 2, 4, 4])

    def test_handles_already_sorted_values(self) -> None:
        self.assertEqual(pancake_sort([1, 2, 3, 4]), [1, 2, 3, 4])

    def test_handles_reverse_sorted_values(self) -> None:
        self.assertEqual(pancake_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_does_not_modify_original_list(self) -> None:
        values = [4, 1, 3, 2]
        pancake_sort(values)
        self.assertEqual(values, [4, 1, 3, 2])


if __name__ == "__main__":
    unittest.main()
