"""05_bubble_sort.py

Algorithm Study - Bubble Sort

Bubble Sort repeatedly steps through the list, compares adjacent elements,
and swaps them if they are in the wrong order.

Time complexity: O(n^2)
Space complexity: O(1) for in-place sorting
"""

from typing import List


def bubble_sort(arr: List[int]) -> List[int]:
    """Sort arr in-place using bubble sort and return it."""
    n = len(arr)

    for i in range(n):
        for j in range(0, n - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


if __name__ == "__main__":
    arr = [5, 8, 2, 10, 1, 3, 7, 6, 4, 9]
    bubble_sort(arr)
    print(f"Sorted array: {arr}")

