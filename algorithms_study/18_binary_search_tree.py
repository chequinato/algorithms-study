"""18_binary_search_tree.py

Algorithm Study - Binary Search Tree (BST)

A Binary Search Tree is a node-based data structure where:
- Left subtree values are < node value
- Right subtree values are > node value (assuming no duplicates)

Operations demonstrated:
- insert
- search
- in-order traversal (prints sorted order)

Time complexity:
- Average: O(h) where h is tree height
- Worst: O(n) if the tree becomes unbalanced
Space complexity:
- O(h)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class BSTNode:
    value: int
    left: Optional["BSTNode"] = None
    right: Optional["BSTNode"] = None


class BinarySearchTree:
    def __init__(self) -> None:
        self.root: Optional[BSTNode] = None

    def insert(self, value: int) -> None:
        """Insert value into the BST."""
        self.root = self._insert_recursive(self.root, value)

    def _insert_recursive(self, node: Optional[BSTNode], value: int) -> BSTNode:
        if node is None:
            return BSTNode(value=value)

        if value < node.value:
            node.left = self._insert_recursive(node.left, value)
        elif value > node.value:
            node.right = self._insert_recursive(node.right, value)
        else:
            # If duplicates are not allowed, do nothing.
            pass

        return node

    def search(self, value: int) -> bool:
        """Return True if value exists in the BST, else False."""
        return self._search_recursive(self.root, value)

    def _search_recursive(self, node: Optional[BSTNode], value: int) -> bool:
        if node is None:
            return False
        if value == node.value:
            return True
        if value < node.value:
            return self._search_recursive(node.left, value)
        return self._search_recursive(node.right, value)

    def inorder_traversal(self) -> list[int]:
        """Return values from the BST in sorted (in-order) order."""
        result: list[int] = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node: Optional[BSTNode], out: list[int]) -> None:
        if node is None:
            return
        self._inorder(node.left, out)
        out.append(node.value)
        self._inorder(node.right, out)


if __name__ == "__main__":
    bst = BinarySearchTree()
    for v in [5, 3, 7, 2, 4, 6, 8]:
        bst.insert(v)

    print("In-order traversal (sorted):", bst.inorder_traversal())
    print("Search 4:", bst.search(4))
    print("Search 10:", bst.search(10))

