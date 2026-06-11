"""11_fibonacci_recursive.py

Algorithm Study - Fibonacci (Naive Recursive)

This is the naive recursive version of Fibonacci.
It is much slower than the iterative version because it recomputes
subproblems.

Time complexity: O(2^n) (approximately)
Space complexity: O(n) due to recursion stack
"""


def fibonacci_recursive(n: int) -> int:
    """Return the nth Fibonacci number using naive recursion."""
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


if __name__ == "__main__":
    # NOTE: This version gets slow quickly.
    print(fibonacci_recursive(30))

