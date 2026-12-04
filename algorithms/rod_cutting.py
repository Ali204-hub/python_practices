"""Rod cutting with dynamic programming and cut reconstruction."""


def rod_cut(prices: list[int], length: int | None = None) -> tuple[int, list[int]]:
    """Return maximum revenue and piece lengths for a rod.

    prices[i - 1] is the price of a piece of length i. Cutting has no cost.
    """
    if any(price < 0 for price in prices):
        raise ValueError("prices must be non-negative")
    if length is None:
        length = len(prices)
    if length < 0:
        raise ValueError("length must be non-negative")
    if length > len(prices):
        raise ValueError("price is missing for one or more piece lengths")
    if length == 0:
        return 0, []

    best = [0] * (length + 1)
    first_cut = [0] * (length + 1)
    for size in range(1, length + 1):
        for piece in range(1, size + 1):
            revenue = prices[piece - 1] + best[size - piece]
            if revenue > best[size]:
                best[size] = revenue
                first_cut[size] = piece

    cuts = []
    remaining = length
    while remaining:
        piece = first_cut[remaining]
        cuts.append(piece)
        remaining -= piece
    return best[length], cuts
