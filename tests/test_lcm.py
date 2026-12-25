"""Unit tests for the least common multiple utility."""

import unittest

from algorithms.lcm import lcm


class TestLCM(unittest.TestCase):
    def test_common_values(self) -> None:
        self.assertEqual(lcm(12, 18), 36)

    def test_coprime_values(self) -> None:
        self.assertEqual(lcm(7, 5), 35)

    def test_zero_argument(self) -> None:
        self.assertEqual(lcm(0, 8), 0)
        self.assertEqual(lcm(8, 0), 0)

    def test_negative_values(self) -> None:
        self.assertEqual(lcm(-4, 6), 12)

    def test_same_values(self) -> None:
        self.assertEqual(lcm(9, 9), 9)


if __name__ == "__main__":
    unittest.main()
