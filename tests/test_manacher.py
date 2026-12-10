"""Unit tests for Manacher's longest palindromic substring algorithm."""

import unittest

from algorithms.manacher import longest_palindromic_substring


class TestManacher(unittest.TestCase):
    def test_finds_odd_length_palindrome(self) -> None:
        self.assertEqual(longest_palindromic_substring("babad"), "bab")

    def test_finds_even_length_palindrome(self) -> None:
        self.assertEqual(longest_palindromic_substring("cbbd"), "bb")

    def test_returns_entire_string_when_it_is_a_palindrome(self) -> None:
        self.assertEqual(longest_palindromic_substring("racecar"), "racecar")

    def test_returns_first_palindrome_when_lengths_tie(self) -> None:
        self.assertEqual(longest_palindromic_substring("abacdfgdcaba"), "aba")

    def test_handles_empty_and_single_character_inputs(self) -> None:
        self.assertEqual(longest_palindromic_substring(""), "")
        self.assertEqual(longest_palindromic_substring("x"), "x")

    def test_handles_repeated_characters(self) -> None:
        self.assertEqual(longest_palindromic_substring("aaaaaa"), "aaaaaa")

    def test_handles_special_characters_without_sentinels(self) -> None:
        self.assertEqual(longest_palindromic_substring("!a!b!"), "!a!")

    def test_rejects_non_string_input(self) -> None:
        with self.assertRaises(TypeError):
            longest_palindromic_substring(None)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
