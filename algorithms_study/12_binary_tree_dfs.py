"""12_binary_tree_dfs.py

Algorithm Study - Binary Tree DFS (Depth-First Search)

This example builds a small binary tree and performs a recursive DFS traversal
(pre-order style: process node -> left -> right).

Time complexity: O(n)
Space complexity: O(h) where h is the tree height (recursion stack)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Node:
    value: int
    left: Optional[Node] = None
    right: Optional[Node] = None


def dfs(node: Optional[Node]) -> None:
    """Perform DFS traversal and print node values."""
    if node is None:
        return

    # Process current node
    print(node.value)

    # Visit left subtree
    dfs(node.left)

    # Visit right subtree
    dfs(node.right)


if __name__ == "__main__":
    # Create example binary tree:
    #        1
    #      /   \
    #     2     3
    #    / \
    #   4   5
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)

    print("DFS Traversal:")
    dfs(root)

