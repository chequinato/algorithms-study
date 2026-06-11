"""17_dijkstra_shortest_paths.py

Algorithm Study - Dijkstra's Algorithm (Shortest Paths)

Dijkstra finds the shortest path distances from a source node to all other
nodes in a weighted graph.

Requirements:
- All edge weights must be non-negative.

Approach:
- Maintain a set of unvisited nodes.
- Always expand the node with the smallest tentative distance.

Time complexity:
- O((V + E) log V) using a priority queue
Space complexity:
- O(V + E)

Graph representation:
- adjacency list: {node: [(neighbor, weight), ...], ...}
"""

from __future__ import annotations

import heapq
from typing import Dict, Hashable, Iterable, List, Tuple

Node = Hashable


def dijkstra(graph: Dict[Node, List[Tuple[Node, float]]], source: Node) -> Dict[Node, float]:
    """Return the shortest distances from source to every reachable node."""
    # Initialize distances
    dist: Dict[Node, float] = {node: float("inf") for node in graph}
    dist[source] = 0.0

    # Priority queue entries: (distance, node)
    pq: List[Tuple[float, Node]] = [(0.0, source)]

    visited = set()

    while pq:
        current_dist, node = heapq.heappop(pq)

        if node in visited:
            continue
        visited.add(node)

        # If we got a stale entry, skip (optional guard)
        if current_dist > dist[node]:
            continue

        for neighbor, weight in graph.get(node, []):
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights")

            new_dist = current_dist + weight
            if new_dist < dist.get(neighbor, float("inf")):
                dist[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    return dist


if __name__ == "__main__":
    graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": [],
    }

    distances = dijkstra(graph, "A")
    for node, d in distances.items():
        print(f"Distance from A to {node}: {d}")

