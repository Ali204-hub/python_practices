"""Fibonacci search for an ascending sorted list.

The search narrows its range using Fibonacci numbers rather than midpoint
halving. Time complexity: O(log n); auxiliary space: O(1).
"""


def fibonacci_search(values: list[int], target: int) -> int | None:
    """Return an index of target, or None if it is absent.

    The input must be sorted in ascending order. With duplicates, any
    matching index may be returned.
    """
    size = len(values)
    if size == 0:
        return None

    fib_two_back = 0
    fib_one_back = 1
    fib_current = fib_two_back + fib_one_back

    while fib_current < size:
        fib_two_back, fib_one_back = fib_one_back, fib_current
        fib_current = fib_two_back + fib_one_back

    offset = -1

    while fib_current > 1:
        index = min(offset + fib_two_back, size - 1)

        if values[index] < target:
            fib_current = fib_one_back
            fib_one_back = fib_two_back
            fib_two_back = fib_current - fib_one_back
            offset = index
        elif values[index] > target:
            fib_current = fib_two_back
            fib_one_back -= fib_two_back
            fib_two_back = fib_current - fib_one_back
        else:
            return index

    next_index = offset + 1
    if fib_one_back and next_index < size and values[next_index] == target:
        return next_index

    return None


def main() -> None:
    """Demonstrate Fibonacci search."""
    numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for target in (23, 2, 91, 20):
        print(f"{target}: {fibonacci_search(numbers, target)}")


if __name__ == "__main__":
    main()
