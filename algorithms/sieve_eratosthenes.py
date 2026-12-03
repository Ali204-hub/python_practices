"""Sieve of Eratosthenes for generating prime numbers up to a limit."""


def primes_up_to(limit: int) -> list[int]:
    """Return all prime numbers less than or equal to limit."""
    if limit < 2:
        return []

    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False

    candidate = 2
    while candidate * candidate <= limit:
        if is_prime[candidate]:
            for multiple in range(candidate * candidate, limit + 1, candidate):
                is_prime[multiple] = False
        candidate += 1

    return [number for number, prime in enumerate(is_prime) if prime]


def _test_primes_up_to() -> None:
    assert primes_up_to(1) == []
    assert primes_up_to(2) == [2]
    assert primes_up_to(10) == [2, 3, 5, 7]
    assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]
    assert primes_up_to(30)[-3:] == [19, 23, 29]


if __name__ == "__main__":
    _test_primes_up_to()
    print("All Sieve of Eratosthenes tests passed.")
