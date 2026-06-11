"""10_fibonacci_iterative.py

Algorithm Study - Fibonacci (Iterative / Bottom-Up)

Computes the nth Fibonacci number using an iterative approach.
F(0)=0, F(1)=1 and F(n)=F(n-1)+F(n-2).

Time complexity: O(n)
Space complexity: O(1)
"""


def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number."""
    a, b = 0, 1

    # After k iterations, 'a' equals F(k).
    for _ in range(n):
        a, b = b, a + b

    return a


if __name__ == "__main__":
    print(fibonacci(100))

