from collections import Counter, OrderedDict, deque
from collections.abc import Iterable
from math import isqrt
import re


# P01
def area(width: int, height: int) -> int:
    return width * height


# P02
def duration(seconds: int) -> tuple[int, int, int]:
    hours, remaining = divmod(seconds, 3600)
    minutes, seconds = divmod(remaining, 60)
    return hours, minutes, seconds


# P03
def prime(number: int) -> bool:
    return number >= 2 and all(number % d for d in range(2, isqrt(number) + 1))


# P04
def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


# P05
def rotate(values: list[int], steps: int) -> list[int]:
    if not values:
        return []
    cut = steps % len(values)
    return values[cut:] + values[:cut]


# P06
def palindrome(text: str) -> bool:
    left, right = 0, len(text) - 1
    while left < right:
        if not text[left].isalnum():
            left += 1
        elif not text[right].isalnum():
            right -= 1
        elif text[left].lower() != text[right].lower():
            return False
        else:
            left, right = left + 1, right - 1
    return True


# P07
def frequencies(words: Iterable[str]) -> dict[str, int]:
    result: dict[str, int] = {}
    for word in words:
        result[word] = result.get(word, 0) + 1
    return result


# P08
def order_jobs(jobs: list[tuple[int, str]]) -> list[tuple[int, str]]:
    return sorted(jobs, key=lambda job: job[0])


# P09
def parse_field(text: str) -> int | None:
    if not re.fullmatch(r"-?[0-9]+", text):
        return None
    negative = text.startswith("-")
    digits = text.removeprefix("-").lstrip("0") or "0"
    if len(digits) > 5:
        return None
    value = int(digits) * (-1 if negative else 1)
    return value if -32768 <= value <= 32767 else None


# P10
def adjacent(values: Iterable[int]) -> list[tuple[int, int]]:
    items = iter(values)
    previous = next(items, None)
    if previous is None:
        return []
    result = []
    for item in items:
        result.append((previous, item))
        previous = item
    return result


# P11
class BoundedCounter:
    def __init__(self, limit: int):
        if limit < 0:
            raise ValueError("negative limit")
        self._limit = limit
        self._value = 0

    @property
    def value(self) -> int:
        return self._value

    def increment(self) -> bool:
        if self._value == self._limit:
            return False
        self._value += 1
        return True


# P12
def merge(left: list[int], right: list[int]) -> list[int]:
    i = j = 0
    result = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
    return result


# P13
def lower_bound(values: list[int], key: int) -> int:
    low, high = 0, len(values)
    while low < high:
        middle = low + (high - low) // 2
        if values[middle] < key:
            low = middle + 1
        else:
            high = middle
    return low


# P14
def max_subarray(values: list[int]) -> int:
    if not values:
        raise ValueError("expected a nonempty sequence")
    ending = best = values[0]
    for index in range(1, len(values)):
        value = values[index]
        ending = max(value, ending + value)
        best = max(best, ending)
    return best


# P15
def shortest_hops(graph: list[list[int]], source: int, target: int) -> int:
    pending = deque([source])
    distance = [-1] * len(graph)
    distance[source] = 0
    while pending:
        node = pending.popleft()
        if node == target:
            return distance[node]
        for neighbor in graph[node]:
            if distance[neighbor] == -1:
                distance[neighbor] = distance[node] + 1
                pending.append(neighbor)
    return -1


# P16
def balanced(text: str) -> bool:
    matches = {")": "(", "]": "[", "}": "{"}
    pending: list[str] = []
    for char in text:
        if char in "([{":
            pending.append(char)
        elif not pending or pending.pop() != matches.get(char):
            return False
    return not pending


# P17
def longest_unique(text: str) -> int:
    after: dict[str, int] = {}
    left = best = 0
    for right, char in enumerate(text):
        left = max(left, after.get(char, 0))
        best = max(best, right + 1 - left)
        after[char] = right + 1
    return best


# P18
def top_words(words: Iterable[str], k: int) -> list[str]:
    counts = Counter(words)
    return sorted(counts, key=lambda word: (-counts[word], word))[:k]


# P19
def merge_intervals(intervals: Iterable[tuple[int, int]]) -> list[tuple[int, int]]:
    result: list[tuple[int, int]] = []
    for start, end in sorted(intervals):
        if not result or start > result[-1][1]:
            result.append((start, end))
        else:
            old_start, old_end = result[-1]
            result[-1] = old_start, max(old_end, end)
    return result


# P20
class Lru:
    def __init__(self, capacity: int):
        if capacity < 0:
            raise ValueError("negative capacity")
        self._capacity = capacity
        self._entries: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int | None:
        if key not in self._entries:
            return None
        self._entries.move_to_end(key)
        return self._entries[key]

    def put(self, key: int, value: int) -> None:
        if not self._capacity:
            return
        if key in self._entries:
            self._entries.move_to_end(key)
        elif len(self._entries) == self._capacity:
            self._entries.popitem(last=False)
        self._entries[key] = value


# TESTS
if __name__ == "__main__":
    assert area(7, 4) == 28 and area(0, 4) == 0
    assert duration(3661) == (1, 1, 1) and duration(3599) == (0, 59, 59)
    assert duration(0) == (0, 0, 0)
    assert not prime(-7) and not prime(1) and prime(2) and prime(29) and not prime(25)
    assert gcd(48, 18) == 6 and gcd(0, 7) == 7 and gcd(0, 0) == 0
    assert rotate([1, 2, 3, 4, 5], 7) == [3, 4, 5, 1, 2] and rotate([], 12) == []
    assert palindrome("A man, a plan, a canal: Panama!") and palindrome("")
    assert not palindrome("ab")
    assert frequencies(["pear", "apple", "apple"]) == {"apple": 2, "pear": 1}
    assert frequencies([]) == {}
    assert order_jobs([(2, "Pear"), (1, "Apple"), (2, "Plum")]) == [
        (1, "Apple"), (2, "Pear"), (2, "Plum")
    ]
    assert parse_field("-32768") == -32768 and parse_field("42") == 42
    assert parse_field("0" * 5000 + "42") == 42
    assert all(parse_field(case) is None for case in ("+1", "1x", "32768", "", "-"))
    assert adjacent(iter([2, 4, 6])) == [(2, 4), (4, 6)] and adjacent([2]) == []
    counter = BoundedCounter(2)
    assert counter.increment() and counter.increment() and not counter.increment()
    assert counter.value == 2 and not BoundedCounter(0).increment()
    assert merge([1, 3, 8], [2, 3]) == [1, 2, 3, 3, 8] and merge([], [1]) == [1]
    assert lower_bound([1, 3, 3, 8], 3) == 1 and lower_bound([1, 3, 3, 8], 9) == 4
    assert lower_bound([], 9) == 0
    assert max_subarray([-8, -3, -5]) == -3
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    graph = [[1, 2], [3], [0, 3], [], []]
    assert shortest_hops(graph, 0, 3) == 2 and shortest_hops(graph, 0, 4) == -1
    assert shortest_hops(graph, 4, 4) == 0
    assert balanced("([]{})") and balanced("") and not balanced("([)]")
    assert not balanced("]") and not balanced("x")
    assert longest_unique("abba") == 2 and longest_unique("abcabcbb") == 3
    assert longest_unique("") == 0
    assert top_words("abbbccc d".replace(" ", ""), 2) == ["b", "c"]
    assert top_words("abbccad", 2) == ["a", "b"] and top_words("a", 0) == []
    assert merge_intervals([(7, 8), (1, 3), (3, 5)]) == [(1, 5), (7, 8)]
    assert merge_intervals([]) == []
    cache = Lru(2)
    cache.put(1, 10)
    cache.put(2, 20)
    assert cache.get(1) == 10
    cache.put(3, 30)
    assert cache.get(2) is None and cache.get(3) == 30
    cache.put(1, 11)
    assert cache.get(1) == 11
    disabled = Lru(0)
    disabled.put(1, 2)
    assert disabled.get(1) is None
    print("All practice checks passed")
