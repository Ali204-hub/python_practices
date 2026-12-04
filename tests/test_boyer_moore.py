import unittest

from algorithms.boyer_moore import boyer_moore_search


class TestBoyerMooreSearch(unittest.TestCase):
    def test_single_match(self):
        self.assertEqual(boyer_moore_search("HERE IS A SIMPLE EXAMPLE", "EXAMPLE"), [17])

    def test_multiple_overlapping_matches(self):
        self.assertEqual(boyer_moore_search("aaaaa", "aaa"), [0, 1, 2])

    def test_no_match(self):
        self.assertEqual(boyer_moore_search("python", "java"), [])

    def test_empty_pattern(self):
        self.assertEqual(boyer_moore_search("abc", ""), [0, 1, 2, 3])

    def test_pattern_longer_than_text(self):
        self.assertEqual(boyer_moore_search("ab", "abcd"), [])

    def test_repeated_prefix_and_unicode(self):
        self.assertEqual(boyer_moore_search("🙂a🙂a🙂", "🙂a"), [0, 2])


if __name__ == "__main__":
    unittest.main()
