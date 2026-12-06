"""Shortest paths in graphs whose edge weights are only zero or one.

The graph is a directed adjacency list of (neighbor, weight) pairs.
Use a deque to process zero-cost edges before one-cost edges.

Time complexity: O(V + E); auxiliary space: O(V + E).

Run: python algorithms/zero_one_bfs.py
"""

from collections import deque


def zero_one_bfs(
    graph: dict[str, list[tuple[str, int]]], start: str, goal: str
) -> tuple[int, list[str]] | None:
    """Return (minimum_cost, path), or None when goal is unreachable.

    Raises ValueError if an edge is malformed or its weight is not 0 or 1.
    The input graph is not modified.
    """
    for neighbors in graph.values():
        for edge in neighbors:
            if not isinstance(edge, (tuple, list)) or len(edge) != 2:
                raise ValueError("Each edge must contain a neighbor and a weight.")
            _, weight = edge
            if isinstance(weight, bool) or weight not in (0, 1):
                raise ValueError("0-1 BFS requires every edge weight to be 0 or 1.")

    distances: dict[str, int] = {start: 0}
    parents: dict[str, str] = {}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor, weight in graph.get(current, []):
            candidate = distances[current] + weight
            if candidate >= distances.get(neighbor, float("inf")):
                continue

            distances[neighbor] = candidate
            parents[neighbor] = current

            if weight == 0:
                queue.appendleft(neighbor)
            else:
                queue.append(neighbor)

    if goal not in distances:
        return None

    path = [goal]
    while path[-1] != start:
        path.append(parents[path[-1]])
    path.reverse()
    return distances[goal], path


def main() -> None:
    """Demonstrate a minimum-cost route with free and paid edges."""
    graph = {
        "A": [("B", 1), ("C", 0)],
        "B": [("D", 0)],
        "C": [("B", 0), ("D", 1)],
        "D": [],
    }
    result = zero_one_bfs(graph, "A", "D")
    print("Minimum-cost route:", result)


if __name__ == "__main__":
    main()
