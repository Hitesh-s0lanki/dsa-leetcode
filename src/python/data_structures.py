"""Runnable examples of Python's built-in and standard-library data structures.

Run from the project root: python3 src/python/data_structures.py
No third-party packages are required.
"""

from array import array
from bisect import bisect_left, insort
from collections import Counter, defaultdict, deque
import heapq
from queue import Queue


def list_example():
    """List: ordered, mutable sequence; allows duplicates."""
    numbers = [10, 20, 30]
    numbers.append(40)  # Add at the end: O(1) amortized.
    numbers.extend([50, 60])
    numbers.insert(1, 15)  # Inserting in the middle takes O(n).
    numbers[0] = 5  # Access/update by index: O(1).
    numbers.remove(30)  # Remove the first matching value; O(n).
    last = numbers.pop()  # Remove and return the last item.
    print("List:", numbers, "slice:", numbers[1:3], "removed:", last)


def stack_example():
    """Stack: last in, first out (LIFO); use a list."""
    stack = []
    stack.append("first")  # Push: O(1) amortized.
    stack.append("second")
    print("Stack peek:", stack[-1])
    print("Stack pop:", stack.pop())  # Pop from the end: O(1).
    while stack:  # Guard against popping an empty stack (IndexError).
        print("Stack remaining:", stack.pop())


def queue_example():
    """Queue: first in, first out (FIFO); use deque for local work."""
    queue = deque()
    queue.append("first")  # Enqueue on the right: O(1).
    queue.append("second")
    print("Queue front:", queue[0])
    while queue:  # popleft() on an empty deque raises IndexError.
        print("Queue dequeue:", queue.popleft())  # O(1).
    # Avoid list.pop(0) for queues: it shifts the remaining items, O(n).


def deque_example():
    """Deque: efficient insertion and removal at either end."""
    items = deque([2, 3])
    items.appendleft(1)
    items.append(4)
    print("Deque:", list(items))
    print("Deque remove left/right:", items.popleft(), items.pop())
    recent = deque(maxlen=3)
    recent.extend([1, 2, 3, 4])  # Full deque drops the oldest item.
    print("Last three items:", list(recent))


def thread_safe_queue_example():
    """queue.Queue: synchronized queue for communication between threads."""
    tasks = Queue()
    tasks.put("send email")
    tasks.put("save file")
    # This example has one consumer and a known number of tasks.
    for _ in range(2):
        task = tasks.get()  # Blocks until an item is available.
        try:
            print("Queue task:", task)
        finally:
            tasks.task_done()  # One call per successful get().
    tasks.join()  # Wait until all enqueued tasks have been marked done.
    # get_nowait() raises queue.Empty instead of blocking when empty.
    # Do not use empty() to coordinate threads; its result can become stale.


def tuple_example():
    """Tuple: ordered, immutable sequence."""
    point = (10, 20)
    x, y = point  # Unpack values.
    single = (42,)  # A one-item tuple needs the trailing comma.
    print("Tuple:", point, "coordinates:", x, y, "single:", single)
    # Tuples with only hashable elements can be dictionary keys.


def dictionary_example():
    """Dictionary: insertion-ordered mapping of unique keys to values."""
    scores = {"Alice": 90, "Bob": 80}
    scores["Carol"] = 95  # Insert/update: O(1) average.
    scores["Bob"] = 85
    print("Dictionary lookup:", scores["Alice"])
    print("Missing key default:", scores.get("Dan", 0))
    for name, score in scores.items():
        print("Dictionary item:", name, score)
    scores.pop("Bob")
    # Keys must be hashable (e.g. strings, numbers, suitable tuples).


def set_example():
    """Set: unique hashable elements; no positional order."""
    first = {1, 2, 2, 3}
    second = {3, 4}
    first.add(5)
    first.discard(99)  # No error if absent; remove() would raise KeyError.
    print("Set membership:", 2 in first)  # O(1) average.
    # Sort only to make the demonstration output deterministic.
    print("Set union:", sorted(first | second))
    print("Set intersection:", sorted(first & second))
    print("Set difference:", sorted(first - second))
    print("Immutable set:", sorted(frozenset(first)))
    # Use set() for an empty set; {} creates a dictionary.


def heap_example():
    """Min-heap: retrieve the smallest item or highest-priority task."""
    numbers = [5, 1, 4, 2]
    heapq.heapify(numbers)  # Build a heap in O(n); it is not fully sorted.
    heapq.heappush(numbers, 3)  # O(log n).
    print("Heap minimum:", numbers[0])  # O(1).
    print("Heap pop:", heapq.heappop(numbers))  # O(log n).
    tasks = []
    heapq.heappush(tasks, (2, "write report"))
    heapq.heappush(tasks, (1, "fix bug"))  # Lower number comes first.
    print("Priority task:", heapq.heappop(tasks))
    # Tuple ties compare the next element; add a sequence number when
    # task objects are not comparable or equal priorities need FIFO order.


def counter_example():
    """Counter: dictionary-like frequency counts."""
    counts = Counter(["apple", "banana", "apple", "orange", "banana", "apple"])
    counts.update(["banana"])
    print("Counter:", dict(counts))
    print("Most common:", counts.most_common(2))
    print("Missing count:", counts["pear"])  # Returns zero.


def defaultdict_example():
    """defaultdict: create a default value when a missing key is indexed."""
    groups = defaultdict(list)
    for category, name in [("fruit", "apple"), ("fruit", "banana"), ("veg", "carrot")]:
        groups[category].append(name)
    print("Grouped values:", dict(groups))
    # defaultdict(int) is also useful for counts; missing keys start at 0.


def array_example():
    """array: compact storage for values of one numeric type."""
    numbers = array("i", [10, 20, 30])  # 'i' means signed C integers.
    numbers.append(40)
    numbers[0] = 5
    print("Typed array:", numbers.tolist(), "bytes per item:", numbers.itemsize)


def sorted_list_example():
    """bisect: search a sorted list and find where a value belongs."""
    numbers = [10, 20, 40]
    insort(numbers, 30)  # Maintains order; insertion is O(n).
    index = bisect_left(numbers, 20)  # Binary search: O(log n).
    found = index < len(numbers) and numbers[index] == 20
    print("Sorted list:", numbers, "20 found:", found, "index:", index)


def main():
    examples = [
        list_example,
        stack_example,
        queue_example,
        deque_example,
        thread_safe_queue_example,
        tuple_example,
        dictionary_example,
        set_example,
        heap_example,
        counter_example,
        defaultdict_example,
        array_example,
        sorted_list_example,
    ]
    for example in examples:
        print(f"\n--- {example.__name__} ---")
        example()


if __name__ == "__main__":
    main()
