"""Prim's algorithm for a minimum spanning tree."""


def prim_mst(
    graph: dict[int, list[tuple[int, int]]],
    start: int = 0,
) -> tuple[int, list[tuple[int, int, int]]]:
    """Return the MST total weight and selected (u, v, weight) edges.

    The graph is an undirected weighted adjacency list. A disconnected graph
    raises ValueError because a single spanning tree cannot cover all vertices.
    """
    if not graph:
        return 0, []

    if start not in graph:
        raise ValueError("Start vertex is not in the graph")

    visited = {start}
    edges: list[tuple[int, int, int]] = []
    total_weight = 0

    while len(visited) < len(graph):
        candidate = None

        for u in visited:
            for v, weight in graph[u]:
                if v not in visited and (candidate is None or weight < candidate[2]):
                    candidate = (u, v, weight)

        if candidate is None:
            raise ValueError("Graph is disconnected")

        u, v, weight = candidate
        visited.add(v)
        edges.append(candidate)
        total_weight += weight

    return total_weight, edges


def _test_prim_mst() -> None:
    graph = {
        0: [(1, 2), (3, 6)],
        1: [(0, 2), (2, 3), (3, 8), (4, 5)],
        2: [(1, 3), (4, 7)],
        3: [(0, 6), (1, 8), (4, 9)],
        4: [(1, 5), (2, 7), (3, 9)],
    }
    total, edges = prim_mst(graph)
    assert total == 16
    assert len(edges) == 4

    total, edges = prim_mst({0: [(1, 1)], 1: [(0, 1)]})
    assert total == 1
    assert edges == [(0, 1, 1)]

    total, edges = prim_mst({})
    assert total == 0
    assert edges == []

    total, edges = prim_mst({0: [(1, 4)], 1: [(0, 4), (2, 1)], 2: [(1, 1)]})
    assert total == 5
    assert len(edges) == 2

    try:
        prim_mst({0: [(1, 2)], 1: [(0, 2)], 2: []})
    except ValueError as error:
        assert str(error) == "Graph is disconnected"
    else:
        raise AssertionError("Disconnected graph should raise ValueError")


if __name__ == "__main__":
    _test_prim_mst()
    print("All Prim's algorithm tests passed.")
