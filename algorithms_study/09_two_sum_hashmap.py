"""09_two_sum_hashmap.py

Algorithm Study - Two Sum (Hash Map)

Given an array of integers and a target sum, find indices of two numbers
such that they add up to the target.

This version uses a hash map to achieve O(n) average time.
"""

from typing import Dict, List, Optional, Tuple


def two_sum_hashmap(nums: List[int], target: int) -> Optional[Tuple[int, int]]:
    """Return indices (i, j) such that nums[i] + nums[j] == target."""
    index_by_value: Dict[int, int] = {}

    for i, num in enumerate(nums):
        complement = target - num
        if complement in index_by_value:
            return index_by_value[complement], i
        index_by_value[num] = i

    return None


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9

    result = two_sum_hashmap(nums, target)
    if result is not None:
        print(f"Indices whose values sum to {target}: {result}")
    else:
        print(f"No two numbers sum to {target}.")

