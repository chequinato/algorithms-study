"""01_find_max.py

Algorithm Study - Find the Maximum Number in a List

This script demonstrates how to find the maximum value in an array using
a simple linear scan (O(n)).
"""

from typing import List, Optional


def find_max(nums: List[int]) -> Optional[int]:
    """Return the maximum element in nums.

    Uses a linear scan:
    - If the list is empty, return None.
    - Start by assuming the first element is the max.
    - Update the max whenever a larger value is found.

    Time complexity: O(n)
    Space complexity: O(1)
    """
    if not nums:
        return None

    current_max = nums[0]

    for num in nums:
        if num > current_max:
            current_max = num

    return current_max


if __name__ == "__main__":
    nums = [5, 8, 2, 10, 1]
    result = find_max(nums)
    print(f"The max number is: {result}")

