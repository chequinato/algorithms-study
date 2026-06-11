"""04_insertion_sort.py

Algorithm Study - Insertion Sort

Insertion Sort builds the sorted portion of the array one element at a time.
For each element, it is inserted into its correct position among the previous
sorted elements.

Time complexity: O(n^2) (worst/average), O(n) (best)
Space complexity: O(1) for in-place sorting
"""

from typing import List


def insertion_sort(arr: List[int]) -> List[int]:
    """Sort arr in-place using insertion sort and return it."""
    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1

        # Shift elements greater than 'current' to the right.
        while j >= 0 and arr[j] > current:
            arr[j + 1] = arr[j]
            j -= 1

        # Place 'current' at its correct position.
        arr[j + 1] = current

    return arr


if __name__ == "__main__":
    arr = [5, 8, 2, 10, 1, 3, 7, 6, 4, 9]
    insertion_sort(arr)
    print(f"Sorted array: {arr}")

