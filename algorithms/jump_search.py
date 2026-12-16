"""Jump search for values in an ascending sorted list.

Jump search skips ahead by fixed-size blocks, then scans the candidate block.
Time complexity: O(sqrt(n)); auxiliary space: O(1).

Run: python algorithms/jump_search.py
"""


def jump_search(values: list[int], target: int) -> int | None:
    """Return an index of target, or None when it is not present.

    The input must be sorted in ascending order. With duplicates, any
    matching index may be returned.
    """
    size = len(values)
    if size == 0:
        return None

    step = max(1, int(size ** 0.5))
    block_start = 0
    block_end = step

    while block_start < size and values[min(block_end, size) - 1] < target:
        block_start = block_end
        block_end += step
        if block_start >= size:
            return None

    for index in range(block_start, min(block_end, size)):
        if values[index] == target:
            return index
        if values[index] > target:
            return None

    return None


def main() -> None:
    """Demonstrate jump search with present and absent values."""
    numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for target in (23, 2, 91, 20):
        print(f"{target}: {jump_search(numbers, target)}")


if __name__ == "__main__":
    main()
