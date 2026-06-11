"""16_quick_sort.py

Algorithm Study - Quick Sort

Quick Sort is an in-place divide-and-conquer sorting algorithm.

Concept:
- Pick a pivot element.
- Partition the array so that:
  elements < pivot are on the left
  elements > pivot are on the right
- Recursively sort left and right partitions.

Time complexity:
- Average: O(n log n)
- Worst: O(n^2) (e.g., already sorted data with bad pivot choice)
Space complexity:
- O(log n) average due to recursion stack
"""

from __future__ import annotations

from typing import List, TypeVar

T = TypeVar("T")


def quick_sort(arr: List[T]) -> List[T]:
    """Return a new sorted list using quick sort (does NOT sort in-place)."""
    copy = arr[:]
    _quick_sort_in_place(copy, 0, len(copy) - 1)
    return copy


def _quick_sort_in_place(arr: List[T], low: int, high: int) -> None:
    if low >= high:
        return

    pivot_index = _partition(arr, low, high)
    _quick_sort_in_place(arr, low, pivot_index - 1)
    _quick_sort_in_place(arr, pivot_index + 1, high)


def _partition(arr: List[T], low: int, high: int) -> int:
    """Lomuto partition scheme using the last element as pivot."""
    pivot = arr[high]
    i = low  # place for elements < pivot

    for j in range(low, high):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1

    arr[i], arr[high] = arr[high], arr[i]
    return i


if __name__ == "__main__":
    arr = [5, 2, 8, 1, 3, 7, 6, 4]
    print("Original:", arr)
    print("Sorted:", quick_sort(arr))

