"""Find articulation points in an undirected graph using Tarjan's algorithm.

An articulation point (cut vertex) is a vertex whose removal increases the
number of connected components. The DFS-based algorithm runs in O(V + E)
time and uses O(V) auxiliary space.
"""


def articulation_points(graph: dict[int, list[int]]) -> set[int]:
    """Return all articulation points in an undirected adjacency-list graph.

    Vertices should be integer keys. Include every vertex in the dictionary,
    even isolated vertices. Each undirected edge should be represented in
    both endpoint adjacency lists.
    """
    discovery: dict[int, int] = {}
    low: dict[int, int] = {}
    parent: dict[int, int | None] = {}
    result: set[int] = set()
    time = 0

    def visit(vertex: int) -> None:
        nonlocal time
        time += 1
        discovery[vertex] = low[vertex] = time
        children = 0

        for neighbor in graph.get(vertex, []):
            if neighbor not in discovery:
                parent[neighbor] = vertex
                children += 1
                visit(neighbor)
                low[vertex] = min(low[vertex], low[neighbor])

                if parent.get(vertex) is None and children > 1:
                    result.add(vertex)
                elif parent.get(vertex) is not None and low[neighbor] >= discovery[vertex]:
                    result.add(vertex)
            elif neighbor != parent.get(vertex):
                low[vertex] = min(low[vertex], discovery[neighbor])

    for vertex in graph:
        if vertex not in discovery:
            parent[vertex] = None
            visit(vertex)

    return result


def main() -> None:
    """Demonstrate cut-vertex detection."""
    graph = {
        0: [1, 2],
        1: [0, 2, 3],
        2: [0, 1],
        3: [1, 4],
        4: [3],
    }
    print("Articulation points:", articulation_points(graph))


if __name__ == "__main__":
    main()
