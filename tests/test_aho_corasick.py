"""Unit tests for the Aho-Corasick multi-pattern matcher."""

import unittest

from algorithms.aho_corasick import find_all_matches


class TestAhoCorasick(unittest.TestCase):
    def test_finds_multiple_patterns(self) -> None:
        self.assertEqual(
            find_all_matches("ushers", ["he", "she", "hers"]),
            {"he": [2], "she": [1], "hers": [2]},
        )

    def test_finds_overlapping_occurrences(self) -> None:
        self.assertEqual(find_all_matches("aaaa", ["aa"]), {"aa": [0, 1, 2]})

    def test_finds_suffix_patterns_through_failure_links(self) -> None:
        self.assertEqual(
            find_all_matches("ushers", ["ers", "she", "he"]),
            {"ers": [3], "she": [1], "he": [2]},
        )

    def test_returns_empty_lists_when_no_pattern_matches(self) -> None:
        self.assertEqual(find_all_matches("python", ["java", "rust"]),
                         {"java": [], "rust": []})

    def test_duplicate_patterns_are_reported_once(self) -> None:
        self.assertEqual(find_all_matches("banana", ["ana", "ana"]),
                         {"ana": [1, 3]})

    def test_empty_pattern_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            find_all_matches("sample", [""])

    def test_rejects_non_string_inputs(self) -> None:
        with self.assertRaises(TypeError):
            find_all_matches(123, ["12"])  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            find_all_matches("sample", ["sam", 1])  # type: ignore[list-item]

    def test_empty_text_and_pattern_list(self) -> None:
        self.assertEqual(find_all_matches("", ["abc"]), {"abc": []})
        self.assertEqual(find_all_matches("anything", []), {})


if __name__ == "__main__":
    unittest.main()
