"""Boyer-Moore string search using the bad-character heuristic."""


def boyer_moore_search(text: str, pattern: str) -> list[int]:
    """Return all starting indices of pattern in text.

    An empty pattern matches at every boundary in the text.
    """
    if pattern == "":
        return list(range(len(text) + 1))
    if len(pattern) > len(text):
        return []

    last = {char: index for index, char in enumerate(pattern)}
    matches = []
    shift = 0
    while shift <= len(text) - len(pattern):
        j = len(pattern) - 1
        while j >= 0 and pattern[j] == text[shift + j]:
            j -= 1
        if j < 0:
            matches.append(shift)
            if shift + len(pattern) < len(text):
                shift += len(pattern) - last.get(text[shift + len(pattern)], -1)
            else:
                shift += 1
        else:
            shift += max(1, j - last.get(text[shift + j], -1))
    return matches
