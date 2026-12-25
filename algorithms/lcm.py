"""Calculate the least common multiple of two integers.

Uses the Euclidean GCD algorithm. Time complexity: O(log(min(a, b)))
for non-zero inputs; auxiliary space: O(1).
"""

from algorithms.gcd import gcd


def lcm(a: int, b: int) -> int:
    """Return the non-negative least common multiple of a and b."""
    if a == 0 or b == 0:
        return 0
    return abs((a // gcd(a, b)) * b)


if __name__ == "__main__":
    print(lcm(12, 18))  # 36
