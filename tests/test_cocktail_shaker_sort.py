"""Unit tests for cocktail shaker sort."""

import unittest

from algorithms.cocktail_shaker_sort import cocktail_shaker_sort


class TestCocktailShakerSort(unittest.TestCase):
    def test_sorts_unsorted_values(self) -> None:
        self.assertEqual(
            cocktail_shaker_sort([5, 1, 4, 2, 8, 0, 2]),
            [0, 1, 2, 2, 4, 5, 8],
        )

    def test_handles_empty_and_single_item_lists(self) -> None:
        self.assertEqual(cocktail_shaker_sort([]), [])
        self.assertEqual(cocktail_shaker_sort([7]), [7])

    def test_handles_negative_values(self) -> None:
        self.assertEqual(
            cocktail_shaker_sort([3, -4, 0, -1, 8]),
            [-4, -1, 0, 3, 8],
        )

    def test_handles_duplicates(self) -> None:
        self.assertEqual(
            cocktail_shaker_sort([2, 1, 2, 1, 2]),
            [1, 1, 2, 2, 2],
        )

    def test_handles_already_sorted_values(self) -> None:
        self.assertEqual(cocktail_shaker_sort([1, 2, 3, 4]), [1, 2, 3, 4])

    def test_handles_reverse_sorted_values(self) -> None:
        self.assertEqual(cocktail_shaker_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_does_not_modify_original_list(self) -> None:
        values = [4, 1, 3, 2]
        cocktail_shaker_sort(values)
        self.assertEqual(values, [4, 1, 3, 2])


if __name__ == "__main__":
    unittest.main()
