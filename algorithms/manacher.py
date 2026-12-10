"""Find the longest palindromic substring in linear time with Manacher's algorithm.

When multiple longest palindromes exist, the leftmost one is returned.
Time complexity: O(n); auxiliary space: O(n).

Run: python algorithms/manacher.py
"""


def longest_palindromic_substring(text: str) -> str:
    """Return the longest contiguous palindrome in text.

    Empty input returns an empty string. The input is treated as a sequence
    of Python characters; no normalization or case folding is performed.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string.")
    if not text:
        return ""

    # odd[i] and even[i] store palindrome radii around each character
    # and each gap between characters, respectively.
    n = len(text)
    odd = [0] * n
    left, right = 0, -1

    for i in range(n):
        radius = 1 if i > right else min(odd[left + right - i], right - i + 1)
        while i - radius >= 0 and i + radius < n and text[i - radius] == text[i + radius]:
            radius += 1
        odd[i] = radius
        if i + radius - 1 > right:
            left, right = i - radius + 1, i + radius - 1

    even = [0] * n
    left, right = 0, -1

    for i in range(n):
        radius = 0 if i > right else min(even[left + right - i + 1], right - i + 1)
        while i - radius - 1 >= 0 and i + radius < n and text[i - radius - 1] == text[i + radius]:
            radius += 1
        even[i] = radius
        if i + radius - 1 > right:
            left, right = i - radius, i + radius - 1

    best_start, best_length = 0, 1

    for i, radius in enumerate(odd):
        length = 2 * radius - 1
        start = i - radius + 1
        if length > best_length or (length == best_length and start < best_start):
            best_start, best_length = start, length

    for i, radius in enumerate(even):
        length = 2 * radius
        start = i - radius
        if length > best_length or (length == best_length and start < best_start):
            best_start, best_length = start, length

    return text[best_start:best_start + best_length]


def main() -> None:
    """Show the longest palindrome in a sample string."""
    sample = "forgeeksskeegfor"
    print("Input:", sample)
    print("Longest palindrome:", longest_palindromic_substring(sample))


if __name__ == "__main__":
    main()
