"""Matrix Chain Multiplication using dynamic programming."""


def matrix_chain_order(dimensions: list[int]) -> int:
    """Return the minimum scalar multiplications for a matrix chain.

    dimensions [p0, p1, ..., pn] represents matrices:
    p0 x p1, p1 x p2, ..., p(n-1) x pn.
    """
    if len(dimensions) < 2:
        raise ValueError("At least one matrix is required")
    if any(d <= 0 for d in dimensions):
        raise ValueError("Matrix dimensions must be positive")

    matrix_count = len(dimensions) - 1
    if matrix_count == 1:
        return 0

    dp = [[0] * matrix_count for _ in range(matrix_count)]

    for chain_length in range(2, matrix_count + 1):
        for start in range(matrix_count - chain_length + 1):
            end = start + chain_length - 1
            dp[start][end] = float("inf")

            for split in range(start, end):
                cost = (
                    dp[start][split]
                    + dp[split + 1][end]
                    + dimensions[start]
                    * dimensions[split + 1]
                    * dimensions[end + 1]
                )
                dp[start][end] = min(dp[start][end], cost)

    return dp[0][matrix_count - 1]


def _test_matrix_chain_order() -> None:
    assert matrix_chain_order([10, 20]) == 0
    assert matrix_chain_order([10, 20, 30]) == 6000
    assert matrix_chain_order([10, 20, 30, 40]) == 18000
    assert matrix_chain_order([40, 20, 30, 10, 30]) == 26000
    assert matrix_chain_order([5, 10, 3, 12, 5, 50, 6]) == 2010


if __name__ == "__main__":
    _test_matrix_chain_order()
    print("All matrix chain multiplication tests passed.")
