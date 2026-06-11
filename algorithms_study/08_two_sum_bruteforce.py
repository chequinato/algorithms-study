"""08_two_sum_bruteforce.py

Algorithm Study - Two Sum (Brute Force)

Given an array of integers and a target sum, find indices of two numbers
such that they add up to the target.

This version uses brute force (O(n^2)).
"""

from typing import List, Optional, Tuple


def two_sum_bruteforce(nums: List[int], target: int) -> Optional[Tuple[int, int]]:
    """Return a pair of indices (i, j) with nums[i] + nums[j] == target."""
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return i, j
    return None


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9

    result = two_sum_bruteforce(nums, target)
    if result is not None:
        print(f"Indices whose values sum to {target}: {result}")
    else:
        print(f"No two numbers sum to {target}.")

