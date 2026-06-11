"""02_find_min.py

Algorithm Study - Find the Minimum Number in a List

This script demonstrates how to find the minimum value in an array using
a simple linear scan (O(n)).
"""

from typing import List, Optional


def find_min(nums: List[int]) -> Optional[int]:
    """Return the minimum element in nums.

    Time complexity: O(n)
    Space complexity: O(1)
    """
    if not nums:
        return None

    current_min = nums[0]

    for num in nums:
        if num < current_min:
            current_min = num

    return current_min


if __name__ == "__main__":
    nums = [5, 8, 2, 10, 1]
    result = find_min(nums)
    print(f"The min number is: {result}")

