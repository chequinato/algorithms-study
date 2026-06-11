"""13_graph_dfs.py

Algorithm Study - Graph DFS (Depth-First Search)

Performs DFS on a graph represented as an adjacency list.
Includes a 'visited' set to avoid infinite loops in cyclic graphs.

Time complexity: O(V + E)
Space complexity: O(V)
"""

from typing import Dict, List, Set, Hashable


def dfs(graph: Dict[Hashable, List[Hashable]], start) -> None:
    """Run DFS from the start node and print visited nodes."""
    visited: Set[Hashable] = set()

    def _dfs(node) -> None:
        visited.add(node)
        print(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                _dfs(neighbor)

    _dfs(start)


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["E"],
        "D": [],
        "E": [],
    }

    print("DFS traversal starting from 'A':")
    dfs(graph, "A")

