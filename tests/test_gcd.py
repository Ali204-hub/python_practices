"""Unit tests for the Euclidean GCD utility."""

import unittest

from algorithms.gcd import gcd


class TestGCD(unittest.TestCase):
    def test_common_values(self) -> None:
        self.assertEqual(gcd(48, 18), 6)

    def test_coprime_values(self) -> None:
        self.assertEqual(gcd(17, 5), 1)

    def test_zero_argument(self) -> None:
        self.assertEqual(gcd(0, 9), 9)
        self.assertEqual(gcd(9, 0), 9)

    def test_negative_values(self) -> None:
        self.assertEqual(gcd(-24, 18), 6)

    def test_both_zero(self) -> None:
        self.assertEqual(gcd(0, 0), 0)


if __name__ == "__main__":
    unittest.main()
