"""07_binary_search.py

Algorithm Study - Binary Search

Binary search finds the position of a target value in a sorted array.
It works by repeatedly dividing the search space in half.

Time complexity: O(log n)
Space complexity: O(1)
"""

from typing import List


def binary_search(arr: List[int], target: int) -> int:
    """Return the index of target in arr, or -1 if not found."""
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    target = 7

    idx = binary_search(arr, target)
    if idx != -1:
        print(f"Target {target} found at index {idx}.")
    else:
        print(f"Target {target} not found.")

