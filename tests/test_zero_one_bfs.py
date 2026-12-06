"""Unit tests for 0-1 BFS shortest paths."""

import unittest

from algorithms.zero_one_bfs import zero_one_bfs


class TestZeroOneBFS(unittest.TestCase):
    def test_finds_minimum_cost_path(self) -> None:
        graph = {
            "A": [("B", 1), ("C", 0)],
            "B": [("D", 0)],
            "C": [("B", 0), ("D", 1)],
            "D": [],
        }
        self.assertEqual(zero_one_bfs(graph, "A", "D"), (0, ["A", "C", "B", "D"]))

    def test_returns_none_when_goal_is_unreachable(self) -> None:
        self.assertIsNone(zero_one_bfs({"A": [("B", 1)], "B": []}, "A", "C"))

    def test_start_equal_to_goal(self) -> None:
        self.assertEqual(zero_one_bfs({}, "A", "A"), (0, ["A"]))

    def test_handles_zero_weight_cycle(self) -> None:
        graph = {"A": [("B", 0)], "B": [("A", 0), ("C", 1)], "C": []}
        self.assertEqual(zero_one_bfs(graph, "A", "C"), (1, ["A", "B", "C"]))

    def test_rejects_weights_outside_zero_and_one(self) -> None:
        for weight in (-1, 2, 0.5, True, "0"):
            with self.subTest(weight=weight):
                with self.assertRaises(ValueError):
                    zero_one_bfs({"A": [("B", weight)]}, "A", "B")

    def test_rejects_malformed_edges(self) -> None:
        with self.assertRaises(ValueError):
            zero_one_bfs({"A": [("B", 0, "extra")]}, "A", "B")

    def test_does_not_modify_input_graph(self) -> None:
        graph = {"A": [("B", 0)], "B": []}
        original = {node: edges.copy() for node, edges in graph.items()}
        zero_one_bfs(graph, "A", "B")
        self.assertEqual(graph, original)


if __name__ == "__main__":
    unittest.main()
