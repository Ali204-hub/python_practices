"""Find many keywords in one text using the Aho-Corasick automaton.

Build time is proportional to the total pattern length; scanning is
O(len(text) + number_of_matches), after construction. The returned
positions are zero-based start indices and overlapping matches are included.

Run: python algorithms/aho_corasick.py
"""

from collections import deque


def find_all_matches(text: str, patterns: list[str]) -> dict[str, list[int]]:
    """Return every occurrence position for each distinct non-empty pattern.

    Duplicate patterns are reported once. Empty patterns are rejected because
    they match at every boundary and are usually unintended in keyword search.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string.")
    if any(not isinstance(pattern, str) for pattern in patterns):
        raise TypeError("every pattern must be a string.")

    unique_patterns = list(dict.fromkeys(patterns))
    if any(pattern == "" for pattern in unique_patterns):
        raise ValueError("patterns must not contain empty strings.")

    # Each state stores outgoing character transitions, a failure link,
    # and the patterns that end at that state.
    transitions: list[dict[str, int]] = [{}]
    failure = [0]
    outputs: list[set[str]] = [set()]

    for pattern in unique_patterns:
        state = 0
        for char in pattern:
            if char not in transitions[state]:
                transitions[state][char] = len(transitions)
                transitions.append({})
                failure.append(0)
                outputs.append(set())
            state = transitions[state][char]
        outputs[state].add(pattern)

    queue = deque()
    for child in transitions[0].values():
        queue.append(child)

    while queue:
        state = queue.popleft()
        for char, child in transitions[state].items():
            queue.append(child)
            fallback = failure[state]
            while fallback and char not in transitions[fallback]:
                fallback = failure[fallback]
            failure[child] = transitions[fallback].get(char, 0)
            outputs[child].update(outputs[failure[child]])

    matches = {pattern: [] for pattern in unique_patterns}
    state = 0

    for index, char in enumerate(text):
        while state and char not in transitions[state]:
            state = failure[state]
        state = transitions[state].get(char, 0)

        for pattern in outputs[state]:
            matches[pattern].append(index - len(pattern) + 1)

    return matches


def main() -> None:
    """Demonstrate searching several keywords in one pass."""
    text = "ushers and she sells sea shells"
    patterns = ["he", "she", "hers", "sea"]
    print(find_all_matches(text, patterns))


if __name__ == "__main__":
    main()
