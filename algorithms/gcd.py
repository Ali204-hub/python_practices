"""Calculate the greatest common divisor with Euclid's algorithm.

Time complexity: O(log(min(a, b))); auxiliary space: O(1).
"""


def gcd(a: int, b: int) -> int:
    """Return the non-negative greatest common divisor of a and b."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


if __name__ == "__main__":
    print(gcd(48, 18))  # 6
