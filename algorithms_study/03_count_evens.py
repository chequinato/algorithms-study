"""03_count_evens.py

Algorithm Study - Count Even Numbers in a List

This script counts how many even numbers appear in a list.
Time complexity: O(n)
Space complexity: O(1)
"""

from typing import List


def count_evens(nums: List[int]) -> int:
    """Count the numbers divisible by 2."""
    count = 0

    for x in nums:
        if x % 2 == 0:
            count += 1

    return count


if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"Number of even elements: {count_evens(nums)}")

