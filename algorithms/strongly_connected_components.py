"""Strongly connected components using Kosaraju's two-pass algorithm."""


def strongly_connected_components(
    graph: dict[object, list[object]],
) -> list[list[object]]:
    """Return the strongly connected components of a directed graph.

    Vertices mentioned only in adjacency lists are treated as graph vertices.
    The component order follows the graph's insertion/traversal order.
    """
    adjacency = {vertex: list(neighbors) for vertex, neighbors in graph.items()}
    for neighbors in list(adjacency.values()):
        for neighbor in neighbors:
            adjacency.setdefault(neighbor, [])

    reverse = {vertex: [] for vertex in adjacency}
    for vertex, neighbors in adjacency.items():
        for neighbor in neighbors:
            reverse[neighbor].append(vertex)

    visited = set()
    finish_order = []
    for start in adjacency:
        if start in visited:
            continue
        visited.add(start)
        stack = [(start, False)]
        while stack:
            vertex, expanded = stack.pop()
            if expanded:
                finish_order.append(vertex)
                continue
            stack.append((vertex, True))
            for neighbor in reversed(adjacency[vertex]):
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append((neighbor, False))

    visited.clear()
    components = []
    for start in reversed(finish_order):
        if start in visited:
            continue
        component = []
        stack = [start]
        visited.add(start)
        while stack:
            vertex = stack.pop()
            component.append(vertex)
            for neighbor in reverse[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
        components.append(component)
    return components
