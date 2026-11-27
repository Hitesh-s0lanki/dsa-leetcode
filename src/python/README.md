# Python interview snippets

Run each collection from the project root:

```sh
python3 src/python/data_structures.py
python3 src/python/interview_patterns.py
python3 src/python/python_idioms.py
```

Everything uses built-in types or the Python standard library. No installation is needed.

## Interview patterns

[interview_patterns.py](interview_patterns.py) contains reusable functions with
complexity notes, input assumptions, and runnable examples that check their answers.

| Pattern / function | When to use it |
| --- | --- |
| `two_sum` | Find a complement using a hash map |
| `pair_sum_sorted` | Move two pointers through sorted input |
| `longest_unique_substring` | Grow/shrink a variable sliding window |
| `max_window_sum` | Maintain a fixed-size window sum |
| `count_subarrays_sum` | Count target sums, including negative numbers |
| `lower_bound` | Find the first sorted value at least a target |
| `merge_intervals` | Combine overlapping ranges |
| `next_greater_elements` | Keep unresolved indices in a monotonic stack |
| `kth_largest` | Keep the largest k values using a min-heap |
| `bfs_distances` | Find shortest distances in an unweighted graph |
| `dfs_order` | Traverse a graph without recursion |
| `topological_sort` | Order dependencies and detect directed cycles |
| `subsets` | Explore choices with backtracking |
| `min_coins` | Build an unbounded coin-change DP |
| `lis_length` | Find a strictly increasing subsequence length |

[python_idioms.py](python_idioms.py) covers enumeration, sorting keys,
comprehensions, grouping anagrams, prefix sums, itertools, memoization, bit
operations, and pitfalls such as shared matrix rows and mutable defaults.

To practice, explain each function's invariant, complexity, and edge cases before
running its example. Graph snippets expect adjacency-list dictionaries.

## Data structures

| Structure | Python type / module | Common use |
| --- | --- | --- |
| List | `list` | Mutable sequence, indexing, slicing |
| Stack (LIFO) | `list.append()` / `list.pop()` | Undo history, depth-first traversal |
| Queue (FIFO) | `collections.deque` | Breadth-first traversal, local work queues |
| Double-ended queue | `collections.deque` | Add/remove at both ends, recent-item buffers |
| Thread-safe queue | `queue.Queue` | Passing tasks between worker threads |
| Tuple | `tuple` | Fixed records, returning multiple values |
| Dictionary | `dict` | Key-value lookups |
| Set / immutable set | `set` / `frozenset` | Uniqueness, membership, set operations |
| Heap / priority queue | `heapq` | Retrieve the smallest item first |
| Frequency table | `collections.Counter` | Count repeated items |
| Grouped mapping | `collections.defaultdict` | Group values without initializing each key |
| Typed numeric array | `array.array` | Compact sequences of one numeric type |
| Sorted list helpers | `bisect` | Binary search and ordered insertion |

Each function in [data_structures.py](data_structures.py) demonstrates common
operations, with comments on behavior, performance, and common mistakes.
You can also import and run one example:

```sh
cd src/python
python3 -c 'from data_structures import queue_example; queue_example()'
```
