"""Longest Increasing Subsequence using dynamic programming."""


def longest_increasing_subsequence(numbers: list[int]) -> list[int]:
    """Return one longest strictly increasing subsequence."""
    if not numbers:
        return []

    lengths = [1] * len(numbers)
    previous = [-1] * len(numbers)

    best_index = 0

    for i in range(len(numbers)):
        for j in range(i):
            if numbers[j] < numbers[i] and lengths[j] + 1 > lengths[i]:
                lengths[i] = lengths[j] + 1
                previous[i] = j

        if lengths[i] > lengths[best_index]:
            best_index = i

    sequence = []
    while best_index != -1:
        sequence.append(numbers[best_index])
        best_index = previous[best_index]

    return sequence[::-1]


def _test_longest_increasing_subsequence() -> None:
    assert longest_increasing_subsequence([]) == []
    assert longest_increasing_subsequence([5]) == [5]
    assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == [2, 5, 7, 101]
    assert longest_increasing_subsequence([0, 1, 0, 3, 2, 3]) == [0, 1, 3]
    assert longest_increasing_subsequence([7, 7, 7]) == [7]


if __name__ == "__main__":
    _test_longest_increasing_subsequence()
    print("All longest increasing subsequence tests passed.")
