"""Pancake sort using prefix reversals.

The algorithm repeatedly brings the largest remaining value to the end of
the unsorted prefix using at most two prefix flips. Time complexity:
O(n^2); auxiliary space: O(n) for the returned copy.
"""


def pancake_sort(values: list[int]) -> list[int]:
    """Return a sorted copy of values without modifying the input list."""
    result = values.copy()

    for end in range(len(result) - 1, 0, -1):
        max_index = max(range(end + 1), key=result.__getitem__)

        if max_index == end:
            continue

        result[:max_index + 1] = reversed(result[:max_index + 1])
        result[:end + 1] = reversed(result[:end + 1])

    return result


def main() -> None:
    """Demonstrate pancake sort."""
    numbers = [3, 6, 1, 8, 2, 5]
    print("Original:", numbers)
    print("Sorted:  ", pancake_sort(numbers))


if __name__ == "__main__":
    main()
