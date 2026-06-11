"""19_dfs_iterative.py

Algorithm Study - Graph DFS (Iterative)

This script demonstrates Depth-First Search (DFS) on a graph using an
explicit stack (iterative approach).

Why iterative?
- Avoids recursion depth limits.
- Useful for large graphs.

Graph representation:
- adjacency list: {node: [neighbor, ...], ...}

Time complexity: O(V + E)
Space complexity: O(V)
"""

from __future__ import annotations

from typing import Dict, Hashable, List, Set

Node = Hashable


def dfs_iterative(graph: Dict[Node, List[Node]], start: Node) -> list[Node]:
    """Return nodes in the order they are visited by iterative DFS."""
    visited: Set[Node] = set()
    order: List[Node] = []

    stack: List[Node] = [start]

    while stack:
        node = stack.pop()
        if node in visited:
            continue

        visited.add(node)
        order.append(node)

        # To get a deterministic order similar to recursive DFS,
        # push neighbors in reverse.
        neighbors = graph.get(node, [])
        for neighbor in reversed(neighbors):
            if neighbor not in visited:
                stack.append(neighbor)

    return order


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["E"],
        "D": [],
        "E": [],
    }

    order = dfs_iterative(graph, "A")
    print("DFS order starting from 'A':", order)

