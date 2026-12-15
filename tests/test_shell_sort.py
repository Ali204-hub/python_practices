"""Unit tests for shell sort."""

import unittest

from algorithms.shell_sort import shell_sort


class TestShellSort(unittest.TestCase):
    def test_sorts_unsorted_values(self) -> None:
        self.assertEqual(shell_sort([23, 12, 1, 8, 34, 54, 2, 3]), [1, 2, 3, 8, 12, 23, 34, 54])

    def test_handles_empty_list(self) -> None:
        self.assertEqual(shell_sort([]), [])

    def test_handles_single_item(self) -> None:
        self.assertEqual(shell_sort([9]), [9])

    def test_handles_negative_values(self) -> None:
        self.assertEqual(shell_sort([0, -5, 8, -2, 3]), [-5, -2, 0, 3, 8])

    def test_handles_duplicates(self) -> None:
        self.assertEqual(shell_sort([4, 1, 4, 2, 1]), [1, 1, 2, 4, 4])

    def test_handles_already_sorted_values(self) -> None:
        self.assertEqual(shell_sort([1, 2, 3, 4]), [1, 2, 3, 4])

    def test_handles_reverse_sorted_values(self) -> None:
        self.assertEqual(shell_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_does_not_modify_original_list(self) -> None:
        values = [7, 2, 5, 1]
        shell_sort(values)
        self.assertEqual(values, [7, 2, 5, 1])


if __name__ == "__main__":
    unittest.main()
