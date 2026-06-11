"""15_merge_sort.py

Algorithm Study - Merge Sort

Merge Sort is a divide-and-conquer sorting algorithm.

Steps:
1) Split the array into two halves.
2) Recursively sort both halves.
3) Merge the two sorted halves into a single sorted array.

Time complexity:
- O(n log n) for best/average/worst cases
Space complexity:
- O(n) due to the merge step
"""

from __future__ import annotations

from typing import List, TypeVar

T = TypeVar("T")


def merge_sort(arr: List[T]) -> List[T]:
    """Return a new sorted list using merge sort (does NOT sort in-place)."""
    if len(arr) <= 1:
        return arr[:]

    mid = len(arr) // 2
    left_sorted = merge_sort(arr[:mid])
    right_sorted = merge_sort(arr[mid:])

    return _merge(left_sorted, right_sorted)


def _merge(left: List[T], right: List[T]) -> List[T]:
    """Merge two sorted lists into a single sorted list."""
    merged: List[T] = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Append leftovers
    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged


if __name__ == "__main__":
    arr = [5, 2, 8, 1, 3, 7, 6, 4]
    print("Original:", arr)
    sorted_arr = merge_sort(arr)
    print("Sorted:", sorted_arr)

