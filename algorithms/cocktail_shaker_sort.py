"""Cocktail shaker sort, a bidirectional bubble-sort variation.

Each pass moves a large value rightward, then a small value leftward.
Time complexity: O(n^2) worst/average, O(n) best; auxiliary space: O(n)
for the returned copy.
"""


def cocktail_shaker_sort(values: list[int]) -> list[int]:
    """Return a sorted copy of values, leaving the input unchanged."""
    result = values.copy()
    start = 0
    end = len(result) - 1

    while start < end:
        swapped = False

        for index in range(start, end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True

        if not swapped:
            break

        end -= 1
        swapped = False

        for index in range(end, start, -1):
            if result[index - 1] > result[index]:
                result[index - 1], result[index] = result[index], result[index - 1]
                swapped = True

        if not swapped:
            break

        start += 1

    return result


def main() -> None:
    """Demonstrate cocktail shaker sort."""
    numbers = [5, 1, 4, 2, 8, 0, 2]
    print("Original:", numbers)
    print("Sorted:  ", cocktail_shaker_sort(numbers))


if __name__ == "__main__":
    main()
