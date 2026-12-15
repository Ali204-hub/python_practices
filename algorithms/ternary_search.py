"""Iterative ternary search on an ascending sorted list.

Ternary search divides the current interval into three parts using two
midpoints. Time complexity: O(log n); auxiliary space: O(1).

The input must be sorted in ascending order.

Run: python algorithms/ternary_search.py
"""


def ternary_search(values: list[int], target: int) -> int | None:
    """Return an index of target, or None when target is not present.

    If the list contains duplicates, any matching index may be returned.
    """
    left = 0
    right = len(values) - 1

    while left <= right:
        third = (right - left) // 3
        middle_one = left + third
        middle_two = right - third

        if values[middle_one] == target:
            return middle_one
        if values[middle_two] == target:
            return middle_two

        if target < values[middle_one]:
            right = middle_one - 1
        elif target > values[middle_two]:
            left = middle_two + 1
        else:
            left = middle_one + 1
            right = middle_two - 1

    return None


def main() -> None:
    """Demonstrate successful and unsuccessful searches."""
    numbers = [3, 8, 12, 17, 23, 31, 42, 56, 68]
    for target in (17, 3, 68, 25):
        print(f"{target}: {ternary_search(numbers, target)}")


if __name__ == "__main__":
    main()
