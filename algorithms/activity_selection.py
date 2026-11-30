"""Activity selection using a greedy strategy."""


def select_activities(activities: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Return a maximum-size set of non-overlapping activities.

    Each activity is represented as (start, finish), and activities that
    finish earlier are preferred by the greedy strategy.
    """
    if any(start > finish for start, finish in activities):
        raise ValueError("Activity start cannot be after its finish")

    selected = []
    last_finish = None

    for activity in sorted(activities, key=lambda item: item[1]):
        start, finish = activity
        if last_finish is None or start >= last_finish:
            selected.append(activity)
            last_finish = finish

    return selected


def _test_select_activities() -> None:
    assert select_activities([]) == []
    assert select_activities(
        [(1, 2), (3, 4), (0, 6), (5, 7), (8, 9), (5, 9)]
    ) == [(1, 2), (3, 4), (5, 7), (8, 9)]
    assert select_activities([(0, 1), (1, 2), (2, 3)]) == [
        (0, 1), (1, 2), (2, 3)
    ]
    assert select_activities([(1, 10), (2, 3), (4, 5), (6, 7)]) == [
        (2, 3), (4, 5), (6, 7)
    ]
    assert select_activities([(4, 4), (4, 5), (5, 5)]) == [
        (4, 4), (4, 5), (5, 5)
    ]


if __name__ == "__main__":
    _test_select_activities()
    print("All activity selection tests passed.")
