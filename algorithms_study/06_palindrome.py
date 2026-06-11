"""06_palindrome.py

Algorithm Study - Palindrome Check

A string is a palindrome if it reads the same forwards and backwards.
This implementation uses two pointers moving toward the center.

Time complexity: O(n)
Space complexity: O(1)
"""


def is_palindrome(s: str) -> bool:
    """Return True if s is a palindrome."""
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1

    return True


if __name__ == "__main__":
    word = "arara"
    print(f"{word!r} is palindrome? {is_palindrome(word)}")

