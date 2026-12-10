"""Choose non-overlapping intervals to maximize total profit.

Each job is a (start, end, profit) tuple. A job ending at time t can be
followed by one starting at t. The function returns the maximum profit
and the selected jobs in chronological order.

Time complexity: O(n log n); auxiliary space: O(n).

Run: python algorithms/weighted_interval_scheduling.py
"""

from bisect import bisect_right
from numbers import Real


Job = tuple[int | float, int | float, int | float]


def weighted_interval_scheduling(jobs: list[Job]) -> tuple[int | float, list[Job]]:
    """Return (maximum_profit, selected_jobs) for non-overlapping jobs.

    Jobs with negative profit may be skipped. Input jobs are not modified.
    Raises ValueError for malformed jobs, end times before start times,
    boolean values, or non-finite numeric values.
    """
    normalized: list[Job] = []

    for job in jobs:
        if not isinstance(job, (tuple, list)) or len(job) != 3:
            raise ValueError("Each job must be a (start, end, profit) triple.")

        start, end, profit = job
        values = (start, end, profit)
        if any(isinstance(value, bool) or not isinstance(value, Real) for value in values):
            raise ValueError("Job times and profits must be numeric.")
        if any(isinstance(value, float) and not __import__("math").isfinite(value) for value in values):
            raise ValueError("Job times and profits must be finite.")
        if end < start:
            raise ValueError("A job's end time cannot be before its start time.")

        normalized.append((start, end, profit))

    # Sort by finish time so each job's compatible predecessor is searchable.
    ordered = sorted(normalized, key=lambda job: (job[1], job[0]))
    ends = [job[1] for job in ordered]
    count = len(ordered)

    # predecessor[i] is the last job ending no later than job i starts.
    predecessors = [
        bisect_right(ends, ordered[i][0], 0, i) - 1
        for i in range(count)
    ]

    # dp[i] is the best profit obtainable from the first i sorted jobs.
    dp: list[int | float] = [0] * (count + 1)
    take = [False] * count

    for i, job in enumerate(ordered):
        include = job[2] + dp[predecessors[i] + 1]
        exclude = dp[i]
        if include > exclude:
            dp[i + 1] = include
            take[i] = True
        else:
            dp[i + 1] = exclude

    selected: list[Job] = []
    i = count - 1
    while i >= 0:
        if take[i] and ordered[i][2] + dp[predecessors[i] + 1] == dp[i + 1]:
            selected.append(ordered[i])
            i = predecessors[i]
        else:
            i -= 1

    selected.reverse()
    return dp[count], selected


def main() -> None:
    """Demonstrate choosing the most profitable compatible jobs."""
    jobs = [
        (1, 3, 5),
        (2, 5, 6),
        (4, 6, 5),
        (6, 7, 4),
        (5, 8, 11),
        (7, 9, 2),
    ]
    profit, selected = weighted_interval_scheduling(jobs)
    print("Maximum profit:", profit)
    print("Selected jobs:", selected)


if __name__ == "__main__":
    main()
