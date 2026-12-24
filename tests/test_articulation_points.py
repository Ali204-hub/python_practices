"""Unit tests for articulation point detection."""

import unittest

from algorithms.articulation_points import articulation_points


class TestArticulationPoints(unittest.TestCase):
    def test_finds_cut_vertices_in_sample_graph(self) -> None:
        graph = {
            0: [1, 2],
            1: [0, 2, 3],
            2: [0, 1],
            3: [1, 4],
            4: [3],
        }
        self.assertEqual(articulation_points(graph), {1, 3})

    def test_path_graph_has_internal_cut_vertices(self) -> None:
        graph = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}
        self.assertEqual(articulation_points(graph), {1, 2})

    def test_cycle_has_no_articulation_points(self) -> None:
        graph = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [2, 0]}
        self.assertEqual(articulation_points(graph), set())

    def test_disconnected_graph(self) -> None:
        graph = {
            0: [1],
            1: [0, 2],
            2: [1],
            3: [4],
            4: [3],
            5: [],
        }
        self.assertEqual(articulation_points(graph), {1})

    def test_star_graph_has_center_as_cut_vertex(self) -> None:
        graph = {0: [1, 2, 3], 1: [0], 2: [0], 3: [0]}
        self.assertEqual(articulation_points(graph), {0})

    def test_empty_and_single_vertex_graphs(self) -> None:
        self.assertEqual(articulation_points({}), set())
        self.assertEqual(articulation_points({7: []}), set())


if __name__ == "__main__":
    unittest.main()
