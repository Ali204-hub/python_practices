"""Bucket sort for finite integer or floating-point values.

Values are distributed into buckets using their position in the input range,
each bucket is sorted, and the buckets are concatenated.
Average time: O(n + k) when values are reasonably distributed;
worst-case time: O(n^2) with a simple insertion sort per bucket.
Auxiliary space: O(n + k), where k is the number of buckets.

Run: python algorithms/bucket_sort.py
"""

import math


def bucket_sort(values: list[float]) -> list[float]:
    """Return a sorted copy of finite numeric values.

    Negative values and values outside the [0, 1) interval are supported.
    The original list is not modified. Non-finite values are rejected.
    """
    if not values:
        return []

    for value in values:
        if not math.isfinite(value):
            raise ValueError("bucket_sort accepts only finite numbers")

    minimum = min(values)
    maximum = max(values)
    if minimum == maximum:
        return values.copy()

    bucket_count = len(values)
    buckets: list[list[float]] = [[] for _ in range(bucket_count)]
    value_range = maximum - minimum

    for value in values:
        index = int((value - minimum) / value_range * bucket_count)
        index = min(index, bucket_count - 1)
        buckets[index].append(value)

    result: list[float] = []
    for bucket in buckets:
        bucket.sort()
        result.extend(bucket)

    return result


def main() -> None:
    """Demonstrate bucket sort with negative and decimal values."""
    numbers = [0.42, -3.5, 2.1, 0.32, -1.2, 4.8, 0.23]
    print("Original:", numbers)
    print("Sorted:  ", bucket_sort(numbers))


if __name__ == "__main__":
    main()
