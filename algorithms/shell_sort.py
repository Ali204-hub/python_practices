"""Shell sort using the halving-gap sequence.

Shell sort performs insertion-sort passes over elements separated by a
decreasing gap. With this simple gap sequence, worst-case time complexity
is O(n^2); auxiliary space is O(1) apart from the returned copy.

Run: python algorithms/shell_sort.py
"""


def shell_sort(values: list[int]) -> list[int]:
    """Return a sorted copy of values without modifying the input list."""
    result = values.copy()
    gap = len(result) // 2

    while gap > 0:
        for index in range(gap, len(result)):
            current = result[index]
            position = index

            while position >= gap and result[position - gap] > current:
                result[position] = result[position - gap]
                position -= gap

            result[position] = current

        gap //= 2

    return result


def main() -> None:
    """Demonstrate shell sort."""
    numbers = [23, 12, 1, 8, 34, 54, 2, 3]
    print("Original:", numbers)
    print("Sorted:  ", shell_sort(numbers))
    print("Original remains unchanged:", numbers)


if __name__ == "__main__":
    main()
