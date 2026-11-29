"""Huffman coding tree construction with unit tests."""


import heapq
from collections import Counter


def build_huffman_codes(text: str) -> dict[str, str]:
    """Build prefix-free Huffman codes for the characters in text."""
    if not text:
        return {}

    frequencies = Counter(text)
    if len(frequencies) == 1:
        return {next(iter(frequencies)): "0"}

    heap = []
    order = 0
    for char, frequency in frequencies.items():
        heapq.heappush(heap, (frequency, order, char))
        order += 1

    while len(heap) > 1:
        left_frequency, left_order, left = heapq.heappop(heap)
        right_frequency, right_order, right = heapq.heappop(heap)
        node = (left, right)
        heapq.heappush(
            heap,
            (left_frequency + right_frequency, order, node),
        )
        order += 1

    _, _, tree = heap[0]
    codes = {}

    def assign(node, prefix):
        if isinstance(node, str):
            codes[node] = prefix
            return
        assign(node[0], prefix + "0")
        assign(node[1], prefix + "1")

    assign(tree, "")
    return codes


def _test_huffman_codes() -> None:
    assert build_huffman_codes("") == {}
    assert build_huffman_codes("aaaa") == {"a": "0"}

    codes = build_huffman_codes("abbccc")
    assert set(codes) == {"a", "b", "c"}
    assert len(codes["c"]) <= len(codes["b"]) <= len(codes["a"])

    for first, first_code in codes.items():
        for second, second_code in codes.items():
            if first != second:
                assert not second_code.startswith(first_code)


if __name__ == "__main__":
    _test_huffman_codes()
    print("All Huffman coding tests passed.")
