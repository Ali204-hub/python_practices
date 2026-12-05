import unittest

from algorithms.bipartite_graph import is_bipartite


class TestBipartiteGraph(unittest.TestCase):
    def test_even_cycle(self):
        graph = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
        self.assertTrue(is_bipartite(graph))

    def test_odd_cycle(self):
        graph = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
        self.assertFalse(is_bipartite(graph))

    def test_disconnected_components(self):
        graph = {0: [1], 1: [0], 2: [3, 4], 3: [2, 4], 4: [2, 3]}
        self.assertFalse(is_bipartite(graph))

    def test_isolated_vertices(self):
        self.assertTrue(is_bipartite({1: [], 2: []}))

    def test_self_loop(self):
        self.assertFalse(is_bipartite({1: [1]}))

    def test_neighbor_missing_as_key(self):
        self.assertTrue(is_bipartite({"a": ["b"]}))


if __name__ == "__main__":
    unittest.main()
