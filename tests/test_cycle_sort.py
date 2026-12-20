"""Unit tests for cycle sort."""

import unittest

from algorithms.cycle_sort import cycle_sort


class TestCycleSort(unittest.TestCase):
    def test_sorts_unsorted_values(self) -> None:
        self.assertEqual(cycle_sort([20, 40, 10, 30]), [10, 20, 30, 40])

    def test_handles_duplicates(self) -> None:
        self.assertEqual(cycle_sort([20, 10, 20, 10, 30]), [10, 10, 20, 20, 30])

    def test_handles_all_equal_values(self) -> None:
        self.assertEqual(cycle_sort([4, 4, 4, 4]), [4, 4, 4, 4])

    def test_handles_empty_and_single_item_lists(self) -> None:
        self.assertEqual(cycle_sort([]), [])
        self.assertEqual(cycle_sort([7]), [7])

    def test_handles_negative_values(self) -> None:
        self.assertEqual(cycle_sort([3, -4, 0, -1, 8]), [-4, -1, 0, 3, 8])

    def test_handles_already_sorted_values(self) -> None:
        self.assertEqual(cycle_sort([1, 2, 3, 4]), [1, 2, 3, 4])

    def test_handles_reverse_sorted_values(self) -> None:
        self.assertEqual(cycle_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_does_not_modify_original_list(self) -> None:
        values = [4, 1, 3, 2]
        cycle_sort(values)
        self.assertEqual(values, [4, 1, 3, 2])


if __name__ == "__main__":
    unittest.main()
