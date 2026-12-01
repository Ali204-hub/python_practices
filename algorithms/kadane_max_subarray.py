"""Kadane's algorithm for the maximum subarray sum."""


def max_subarray_sum(numbers: list[int]) -> int:
    """Return the largest sum of any contiguous non-empty subarray."""
    if not numbers:
        raise ValueError("numbers must not be empty")

    current = best = numbers[0]

    for number in numbers[1:]:
        current = max(number, current + number)
        best = max(best, current)

    return best


def _test_max_subarray_sum() -> None:
    assert max_subarray_sum([−2, 1, −3, 4, −1, 2, 1, −5, 4]) == 6
    assert max_subarray_sum([1]) == 1
    assert max_subarray_sum([-5, -2, -8]) == -2
    assert max_subarray_sum([5, 4, -1, 7, 8]) == 23
    assert max_subarray_sum([0, -1, 0, -2, 3]) == 3

    try:
        max_subarray_sum([])
    except ValueError as error:
        assert str(error) == "numbers must not be empty"
    else:
        raise AssertionError("Empty input should raise ValueError")


if __name__ == "__main__":
    _test_max_subarray_sum()
    print("All Kadane algorithm tests passed.")
