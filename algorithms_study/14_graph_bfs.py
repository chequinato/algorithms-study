"""14_graph_bfs.py

Algorithm Study - Graph BFS (Breadth-First Search)

BFS explores the graph level by level using a queue.
The graph is represented as an adjacency list.

Time complexity: O(V + E)
Space complexity: O(V)
"""

from collections import deque
from typing import Dict, List, Set, Hashable


def bfs(graph: Dict[Hashable, List[Hashable]], start) -> None:
    """Run BFS from start and print visited nodes in BFS order."""
    visited: Set[Hashable] = {start}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        print(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["E"],
        "D": [],
        "E": [],
    }

    print("BFS traversal starting from 'A':")
    bfs(graph, "A")

