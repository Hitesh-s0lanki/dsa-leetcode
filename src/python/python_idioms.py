"""Python syntax and common interview pitfalls. Standard library only.

Run: python3 src/python/python_idioms.py
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import accumulate, combinations, permutations
from math import gcd


def main():
    numbers = [3, 1, 3, 2]
    print("Index and value:", list(enumerate(numbers)))
    print("Pair sequences:", list(zip(["a", "b"], [10, 20])))
    # zip stops at the shortest input; check lengths if that is unwanted.
    print("Reverse / every other:", numbers[::-1], numbers[::2])
    print("Squares of even values:", [x * x for x in numbers if x % 2 == 0])
    print("Unique, preserving order:", list(dict.fromkeys(numbers)))
    print("Frequencies:", dict(Counter(numbers)))

    records = [("Bob", 80), ("Alice", 90), ("Carol", 90)]
    print("Sort score descending, name ascending:",
          sorted(records, key=lambda item: (-item[1], item[0])))
    # sorted() returns a new list; list.sort() changes it and returns None.

    groups = defaultdict(list)
    for word in ["eat", "tea", "tan", "ate"]:
        groups["".join(sorted(word))].append(word)
    print("Anagram groups:", list(groups.values()))

    prefix = [0] + list(accumulate(numbers))
    left, right = 1, 3  # Half-open interval [left, right).
    print("Range sum:", prefix[right] - prefix[left])
    print("All positive:", all(x > 0 for x in numbers))
    print("Any even:", any(x % 2 == 0 for x in numbers))
    print("Pairs:", list(combinations([1, 2, 3], 2)))
    print("Arrangements:", list(permutations([1, 2, 3], 2)))
    # Keep itertools results lazy for large inputs; permutations grow fast.

    @lru_cache(maxsize=None)
    def fibonacci(n):
        """Memoization: O(n) states and stack depth; n must be >= 0."""
        if n < 2:
            return n
        return fibonacci(n - 1) + fibonacci(n - 2)

    print("Memoized Fibonacci:", fibonacci(10))
    # Prefer iterative DP for deep inputs to avoid RecursionError.
    print("GCD:", gcd(18, 24))
    print("Bits / set-bit count:", bin(13), bin(13).count("1"))
    # On Python 3.10+, use (13).bit_count() for the set-bit count.
    print("Clear lowest set bit:", 12 & (12 - 1))
    print("Positive power of two:", 16 > 0 and (16 & (16 - 1)) == 0)

    matrix = [[0] * 3 for _ in range(2)]
    matrix[0][0] = 1
    print("Independent matrix rows:", matrix)
    # [[0] * 3] * 2 aliases the same row: edits affect both rows!
    # A shallow copy (items[:] or items.copy()) also shares nested objects.
    # Use None as a default argument, then create a list inside the function;
    # a default such as def f(items=[]) shares one list across calls.
    # / returns a float; // floors, so -3 // 2 == -2 (not C++ truncation).
    # Use == for values, `is None` for None; `is` tests object identity.
    # Do not add/remove dictionary or set entries while iterating over them.


if __name__ == "__main__":
    main()
