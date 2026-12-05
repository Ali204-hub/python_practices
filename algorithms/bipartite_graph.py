"""Bipartite graph detection using breadth-first two-coloring."""


def is_bipartite(graph: dict[object, list[object]]) -> bool:
    """Return whether an undirected adjacency-list graph is bipartite.

    Vertices appearing only as neighbors are included automatically.
    """
    adjacency = {vertex: list(neighbors) for vertex, neighbors in graph.items()}
    for neighbors in list(adjacency.values()):
        for neighbor in neighbors:
            adjacency.setdefault(neighbor, [])

    colors = {}
    for start in adjacency:
        if start in colors:
            continue
        colors[start] = 0
        queue = [start]
        head = 0
        while head < len(queue):
            vertex = queue[head]
            head += 1
            for neighbor in adjacency[vertex]:
                if neighbor == vertex:
                    return False
                if neighbor not in colors:
                    colors[neighbor] = 1 - colors[vertex]
                    queue.append(neighbor)
                elif colors[neighbor] == colors[vertex]:
                    return False
    return True
