"""Least-significant-digit radix sort for signed integers.

The implementation sorts negative and non-negative values separately,
then combines them. Each digit pass uses a stable counting sort.
Time complexity: O(d * (n + b)), where d is the number of digits and
b is the base (10). Auxiliary space: O(n + b).

Run: python algorithms/radix_sort.py
"""


def _sort_non_negative(values: list[int]) -> list[int]:
    """Sort a copy of non-negative integers using decimal digit passes."""
    result = values.copy()
    if not result:
        return result

    maximum = max(result)
    exponent = 1

    while maximum // exponent > 0:
        counts = [0] * 10
        output = [0] * len(result)

        for value in result:
            digit = (value // exponent) % 10
            counts[digit] += 1

        for digit in range(1, 10):
            counts[digit] += counts[digit - 1]

        # Traverse backward to keep each digit pass stable.
        for value in reversed(result):
            digit = (value // exponent) % 10
            counts[digit] -= 1
            output[counts[digit]] = value

        result = output
        exponent *= 10

    return result


def radix_sort(values: list[int]) -> list[int]:
    """Return signed integers sorted ascending without changing the input."""
    negatives = [-value for value in values if value < 0]
    non_negatives = [value for value in values if value >= 0]

    sorted_negatives = _sort_non_negative(negatives)
    sorted_non_negatives = _sort_non_negative(non_negatives)

    return [-value for value in reversed(sorted_negatives)] + sorted_non_negatives


def main() -> None:
    """Demonstrate radix sort with positive and negative integers."""
    numbers = [170, -45, 75, -90, 802, 24, 2, 66]
    print("Original:", numbers)
    print("Sorted:  ", radix_sort(numbers))


if __name__ == "__main__":
    main()
