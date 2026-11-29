"""Rabin-Karp string search with unit tests."""


def rabin_karp(text: str, pattern: str) -> int:
    """Return the first index of pattern in text, or -1 if absent."""
    if pattern == "":
        return 0
    if len(pattern) > len(text):
        return -1

    base = 256
    modulus = 1_000_000_007
    length = len(pattern)
    high_power = pow(base, length - 1, modulus)

    pattern_hash = 0
    window_hash = 0
    for i in range(length):
        pattern_hash = (pattern_hash * base + ord(pattern[i])) % modulus
        window_hash = (window_hash * base + ord(text[i])) % modulus

    for start in range(len(text) - length + 1):
        if window_hash == pattern_hash and text[start:start + length] == pattern:
            return start

        if start < len(text) - length:
            outgoing = ord(text[start])
            incoming = ord(text[start + length])
            window_hash = (
                (window_hash - outgoing * high_power) * base + incoming
            ) % modulus

    return -1


def _test_rabin_karp() -> None:
    assert rabin_karp("hello world", "world") == 6
    assert rabin_karp("abracadabra", "cad") == 4
    assert rabin_karp("aaaaa", "aaa") == 0
    assert rabin_karp("python", "java") == -1
    assert rabin_karp("abc", "") == 0


if __name__ == "__main__":
    _test_rabin_karp()
    print("All Rabin-Karp tests passed.")
