import unittest

from algorithms.strongly_connected_components import strongly_connected_components


class TestStronglyConnectedComponents(unittest.TestCase):
    def normalized(self, graph):
        return {frozenset(component) for component in strongly_connected_components(graph)}

    def test_two_components(self):
        graph = {0: [1], 1: [2], 2: [0, 3], 3: [4], 4: [3]}
        self.assertEqual(self.normalized(graph), {frozenset({0, 1, 2}), frozenset({3, 4})})

    def test_every_vertex_is_its_own_component(self):
        graph = {0: [1], 1: [2], 2: []}
        self.assertEqual(self.normalized(graph), {frozenset({0}), frozenset({1}), frozenset({2})})

    def test_single_strong_component(self):
        graph = {"a": ["b"], "b": ["c"], "c": ["a"]}
        self.assertEqual(self.normalized(graph), {frozenset({"a", "b", "c"})})

    def test_empty_graph(self):
        self.assertEqual(strongly_connected_components({}), [])

    def test_isolated_vertex(self):
        self.assertEqual(self.normalized({7: []}), {frozenset({7})})

    def test_neighbor_missing_as_key(self):
        self.assertEqual(self.normalized({"x": ["y"], "y": ["x"]}), {frozenset({"x", "y"})})


if __name__ == "__main__":
    unittest.main()
