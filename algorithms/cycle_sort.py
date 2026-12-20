"""Cycle sort, an in-place sorting algorithm that minimizes writes.

Cycle sort places each item directly into its final position by rotating
cycles of values. Time complexity: O(n^2); auxiliary space: O(1) inside
the algorithm (the public function sorts a copy).
"""


def cycle_sort(values: list[int]) -> list[int]:
    """Return a sorted copy of values, leaving the input unchanged.

    Duplicate values are supported. Cycle sort is useful when writes to
    storage are expensive because it performs relatively few assignments.
    """
    result = values.copy()
    size = len(result)

    for cycle_start in range(size - 1):
        item = result[cycle_start]
        position = cycle_start

        for index in range(cycle_start + 1, size):
            if result[index] < item:
                position += 1

        if position == cycle_start:
            continue

        while item == result[position]:
            position += 1

        result[position], item = item, result[position]

        while position != cycle_start:
            position = cycle_start
            for index in range(cycle_start + 1, size):
                if result[index] < item:
                    position += 1

            while item == result[position]:
                position += 1

            result[position], item = item, result[position]

    return result


def main() -> None:
    """Demonstrate cycle sort."""
    numbers = [20, 40, 10, 30, 10]
    print("Original:", numbers)
    print("Sorted:  ", cycle_sort(numbers))


if __name__ == "__main__":
    main()
