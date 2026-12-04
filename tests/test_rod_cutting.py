import unittest

from algorithms.rod_cutting import rod_cut


class TestRodCutting(unittest.TestCase):
    def test_classic_example(self):
        self.assertEqual(rod_cut([1, 5, 8, 9, 10, 17, 17, 20]), (22, [2, 6]))

    def test_best_without_cutting(self):
        self.assertEqual(rod_cut([2, 5, 7, 8], 4), (8, [4]))

    def test_zero_length(self):
        self.assertEqual(rod_cut([2, 5, 7], 0), (0, []))

    def test_empty_price_list(self):
        self.assertEqual(rod_cut([]), (0, []))

    def test_rejects_missing_prices(self):
        with self.assertRaises(ValueError):
            rod_cut([2, 5], 3)

    def test_rejects_negative_prices(self):
        with self.assertRaises(ValueError):
            rod_cut([2, -1, 5])


if __name__ == "__main__":
    unittest.main()
