"""Unit tests for bucket sort."""

import math
import unittest

from algorithms.bucket_sort import bucket_sort


class TestBucketSort(unittest.TestCase):
    def test_sorts_decimal_values(self) -> None:
        self.assertEqual(bucket_sort([0.42, 0.32, 0.23, 0.52, 0.25]), [0.23, 0.25, 0.32, 0.42, 0.52])

    def test_supports_negative_and_positive_values(self) -> None:
        self.assertEqual(bucket_sort([3.0, -2.0, 0.0, -5.0, 1.0]), [-5.0, -2.0, 0.0, 1.0, 3.0])

    def test_handles_empty_list(self) -> None:
        self.assertEqual(bucket_sort([]), [])

    def test_handles_single_value(self) -> None:
        self.assertEqual(bucket_sort([4.5]), [4.5])

    def test_handles_identical_values(self) -> None:
        self.assertEqual(bucket_sort([2.2, 2.2, 2.2]), [2.2, 2.2, 2.2])

    def test_handles_duplicate_values(self) -> None:
        self.assertEqual(bucket_sort([3, 1, 2, 1, 3]), [1, 1, 2, 3, 3])

    def test_does_not_modify_original_list(self) -> None:
        values = [4.0, -1.0, 2.0]
        bucket_sort(values)
        self.assertEqual(values, [4.0, -1.0, 2.0])

    def test_rejects_nan_and_infinity(self) -> None:
        with self.assertRaises(ValueError):
            bucket_sort([1.0, math.nan])
        with self.assertRaises(ValueError):
            bucket_sort([1.0, math.inf])


if __name__ == "__main__":
    unittest.main()
