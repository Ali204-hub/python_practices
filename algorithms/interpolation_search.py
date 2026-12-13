"""Interpolation search for uniformly distributed sorted integers.

It estimates the likely position of a target from the values at the
current interval's boundaries.
Average time: O(log log n) for uniformly distributed data;
worst-case time: O(n). Auxiliary space: O(1).

Run: python algorithms/interpolation_search.py
"""


def interpolation_search(values: list[int], target: int) -> int | None:
    """Return an index of target in ascending sorted values, or None.

    The input must be sorted in ascending order. With duplicates, any
    matching occurrence may be returned.
    """
    low = 0
    high = len(values) - 1

    while low <= high and values[low] <= target <= values[high]:
        if values[low] == values[high]:
            return low if values[low] == target else None

        position = low + (
            (target - values[low]) * (high - low)
            // (values[high] - values[low])
        )

        if values[position] == target:
            return position
        if values[position] < target:
            low = position + 1
        else:
            high = position - 1

    return None


def main() -> None:
    """Demonstrate interpolation search."""
    numbers = [10, 20, 30, 40, 50, 60, 70, 80]
    for target in (40, 10, 80, 55):
        print(f"{target}: {interpolation_search(numbers, target)}")


if __name__ == "__main__":
    main()
