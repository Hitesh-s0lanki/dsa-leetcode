"""Common coding-interview patterns, using only the standard library.

Run: python3 src/python/interview_patterns.py
Complexities assume average O(1) dictionary/set operations.
"""

from bisect import bisect_left
from collections import deque
import heapq


def two_sum(numbers, target):
    """Hash map: return two distinct indices, or None. O(n) time/space."""
    seen = {}
    for index, number in enumerate(numbers):
        complement = target - number
        if complement in seen:
            return seen[complement], index
        seen[number] = index
    return None


def pair_sum_sorted(numbers, target):
    """Two pointers on SORTED input. O(n) time, O(1) extra space."""
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def longest_unique_substring(text):
    """Variable sliding window: return its length. O(n) time/space."""
    last_seen = {}
    left = best = 0
    for right, character in enumerate(text):
        if character in last_seen:
            # Never move the left boundary backward (e.g. for 'abba').
            left = max(left, last_seen[character] + 1)
        last_seen[character] = right
        best = max(best, right - left + 1)
    return best


def max_window_sum(numbers, size):
    """Fixed sliding window. O(n) time, O(1) extra space."""
    if not 1 <= size <= len(numbers):
        raise ValueError("size must be between 1 and len(numbers)")
    total = 0
    for index in range(size):
        total += numbers[index]
    best = total
    for right in range(size, len(numbers)):
        total += numbers[right] - numbers[right - size]
        best = max(best, total)
    return best


def count_subarrays_sum(numbers, target):
    """Prefix sums + frequencies; works with negatives. O(n) time/space."""
    frequencies = {0: 1}  # Empty prefix allows subarrays starting at 0.
    prefix = count = 0
    for number in numbers:
        prefix += number
        count += frequencies.get(prefix - target, 0)
        frequencies[prefix] = frequencies.get(prefix, 0) + 1
    return count


def lower_bound(numbers, target):
    """First index with value >= target, or len(numbers); input is sorted.

    O(log n) time, O(1) space. Equivalent to bisect_left(numbers, target).
    """
    left, right = 0, len(numbers)  # Search interval is [left, right).
    while left < right:
        middle = (left + right) // 2
        if numbers[middle] < target:
            left = middle + 1
        else:
            right = middle
    return left


def merge_intervals(intervals):
    """Merge overlapping closed intervals, including touching endpoints.

    Each interval must satisfy start <= end. O(n log n) time, O(n) space.
    Creates a new result without changing the input.
    """
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def next_greater_elements(numbers):
    """Monotonic stack: next strictly greater value, or None if absent.

    O(n) time/space: each index is pushed and popped at most once.
    """
    result = [None] * len(numbers)
    stack = []  # Indices whose next greater value is still unknown.
    for index, number in enumerate(numbers):
        while stack and numbers[stack[-1]] < number:
            result[stack.pop()] = number
        stack.append(index)
    return result


def kth_largest(numbers, k):
    """Size-k min-heap; duplicates count. O(n log(k+1)) time, O(k) space."""
    if not 1 <= k <= len(numbers):
        raise ValueError("k must be between 1 and len(numbers)")
    heap = []
    for number in numbers:
        heapq.heappush(heap, number)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def bfs_distances(graph, start):
    """Shortest edge counts in an unweighted adjacency-list graph.

    Returns reachable nodes only. O(V + E) time, O(V) extra space.
    """
    distances = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, ()):
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)  # Mark visited BEFORE enqueueing.
    return distances


def dfs_order(graph, start):
    """Iterative depth-first traversal; avoids Python's recursion limit.

    Neighbor collections must be reversible (e.g. lists or tuples).
    O(V + E) time and O(V + E) auxiliary space including pending edges.
    """
    visited, order, stack = set(), [], [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        # Reverse so the first listed neighbor is processed first.
        stack.extend(reversed(graph.get(node, ())))
    return order


def topological_sort(graph):
    """Kahn's algorithm for a directed graph; raises on cycles.

    Include isolated nodes as keys with empty neighbor lists.
    O(V + E) time, O(V) extra space; neighbor lists must be reusable.
    """
    indegree = {node: 0 for node in graph}
    for neighbors in graph.values():
        for neighbor in neighbors:
            indegree[neighbor] = indegree.get(neighbor, 0) + 1
    queue = deque(node for node, degree in indegree.items() if degree == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, ()):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    if len(order) != len(indegree):
        raise ValueError("graph contains a directed cycle")
    return order


def subsets(numbers):
    """Backtracking over positions. O(n * 2**n) output time/space.

    Assumes distinct values if unique subsets are required.
    """
    result, path = [], []

    def visit(start):
        result.append(path.copy())  # Save a snapshot, not the mutable path.
        for index in range(start, len(numbers)):
            path.append(numbers[index])
            visit(index + 1)
            path.pop()  # Undo the choice before trying the next one.

    visit(0)
    return result


def min_coins(coins, amount):
    """Unbounded coin change; return -1 if impossible.

    Positive integer coins and nonnegative integer amount required.
    O(amount * len(coins)) time, O(amount) space.
    """
    if amount < 0 or any(coin <= 0 for coin in coins):
        raise ValueError("amount must be nonnegative and coins positive")
    dp = [0] + [float("inf")] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                dp[total] = min(dp[total], dp[total - coin] + 1)
    return -1 if dp[amount] == float("inf") else dp[amount]


def lis_length(numbers):
    """Strictly increasing subsequence length. O(n log n) time, O(n) space."""
    tails = []
    for number in numbers:
        index = bisect_left(tails, number)
        if index == len(tails):
            tails.append(number)
        else:
            tails[index] = number
    # tails stores minimum possible tails; it need not be a subsequence.
    return len(tails)


def main():
    """Runnable examples with expected answers checked by assertions."""
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    examples = [
        ("Hash map / two sum", two_sum([2, 7, 11, 15], 9), (0, 1)),
        ("Two pointers", pair_sum_sorted([1, 2, 4, 6], 8), (1, 3)),
        ("Variable window", longest_unique_substring("abba"), 2),
        ("Fixed window", max_window_sum([2, 1, 5, 1, 3, 2], 3), 9),
        ("Prefix sums", count_subarrays_sum([1, -1, 1], 1), 3),
        ("Binary search", lower_bound([1, 2, 2, 4], 2), 1),
        ("Intervals", merge_intervals([[1, 3], [2, 6], [8, 10]]),
         [[1, 6], [8, 10]]),
        ("Monotonic stack", next_greater_elements([2, 1, 2, 4, 3]),
         [4, 2, 4, None, None]),
        ("Heap", kth_largest([3, 2, 1, 5, 6, 4], 2), 5),
        ("BFS", bfs_distances(graph, "A"), {"A": 0, "B": 1, "C": 1, "D": 2}),
        ("DFS", dfs_order(graph, "A"), ["A", "B", "D", "C"]),
        ("Topological sort", topological_sort(graph), ["A", "B", "C", "D"]),
        ("Backtracking", subsets([1, 2]), [[], [1], [1, 2], [2]]),
        ("Coin change DP", min_coins([1, 2, 5], 11), 3),
        ("LIS", lis_length([10, 9, 2, 5, 3, 7, 101, 18]), 4),
    ]
    for name, actual, expected in examples:
        assert actual == expected, (name, actual, expected)
        print(f"{name}: {actual}")


if __name__ == "__main__":
    main()
