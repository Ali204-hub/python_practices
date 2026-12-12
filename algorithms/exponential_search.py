"""Exponential search in an ascending sorted sequence.

The algorithm finds a search range by doubling its bound, then applies
binary search inside that range.
Time complexity: O(log n); auxiliary space: O(1).

Run: python algorithms/exponential_search.py
"""


def exponential_search(values: list[int], target: int) -> int | None:
    """Return an index of target in sorted values, or None if it is absent.

    The input must be sorted in ascending order. For duplicates, any
    matching index may be returned.
    """
    size = len(values)
    if size == 0:
        return None
    if values[0] == target:
        return 0

    bound = 1
    while bound < size and values[bound] < target:
        bound *= 2

    left = bound // 2
    right = min(bound, size - 1)

    while left <= right:
        middle = left + (right - left) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return None


def main() -> None:
    """Demonstrate exponential search."""
    numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for target in (23, 2, 91, 50):
        print(f"{target}: {exponential_search(numbers, target)}")


if __name__ == "__main__":
    main()
