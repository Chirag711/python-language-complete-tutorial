# Worked answers


Each solution includes its reasoning and executable code. Run the suite from the repository root using `python tools/check.py`.

## P01

**Rectangle area.** A rectangle has height rows of width unit squares. Multiplication counts the total directly. The domain bound makes the largest result 1,000,000.

O(1) time and space.

```python
def area(width: int, height: int) -> int:
    return width * height
```


[Open full solution file](../practice/solutions.py#L7) · [Question](questions.md#p01)

## P02

**Split a duration.** A quotient counts whole units. After dividing by 3600, only the remainder can contribute to minutes. Using modulo 60 leaves seconds in [0, 60). Use `divmod` to obtain quotient and remainder together.

O(1) time and space for fixed-width inputs.

```python
def duration(seconds: int) -> tuple[int, int, int]:
    hours, remaining = divmod(seconds, 3600)
    minutes, seconds = divmod(remaining, 60)
    return hours, minutes, seconds
```


[Open full solution file](../practice/solutions.py#L12) · [Question](questions.md#p02)

## P03

**Prime check.** Any composite positive number has a factor at most its square root. Trial division rejects it at the first zero remainder. Testing through the square root handles perfect squares. Use `math.isqrt` for the exact bound.

O(sqrt(n)) divisibility tests and O(1) extra storage.

```python
def prime(number: int) -> bool:
    return number >= 2 and all(number % d for d in range(2, isqrt(number) + 1))
```


[Open full solution file](../practice/solutions.py#L19) · [Question](questions.md#p03)

## P04

**Greatest common divisor.** From a = qb + r, any divisor common to a and b divides r, and any divisor common to b and r divides a. Each step shrinks the second argument until it is zero.

O(log(min(a,b))) steps when both inputs are positive, O(1) iterative storage.

```python
def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a
```


[Open full solution file](../practice/solutions.py#L24) · [Question](questions.md#p04)

## P05

**Rotate left.** Only the remainder of k divided by the sequence length matters. Copy the suffix starting at that offset followed by the old prefix. This leaves the input untouched.

O(n) time and O(n) output storage.

```python
def rotate(values: list[int], steps: int) -> list[int]:
    if not values:
        return []
    cut = steps % len(values)
    return values[cut:] + values[:cut]
```


[Open full solution file](../practice/solutions.py#L31) · [Question](questions.md#p05)

## P06

**ASCII palindrome.** Skip ignored bytes on the appropriate side. When both characters are relevant, compare lowercase forms, then shrink the remaining interval. Any mismatch disproves the palindrome. Use `isalnum` and `lower` under the explicit ASCII contract.

O(n) time and O(1) working storage.

```python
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
```


[Open full solution file](../practice/solutions.py#L39) · [Question](questions.md#p06)

## P07

**Frequency map.** Preserve the invariant that each stored count equals the number of its appearances in the processed prefix. Increment only the bucket for the current token. Use a normal dictionary with `get` or a `Counter`.

O(n) expected time and O(u) storage with hashing for u distinct keys, excluding string hashing costs.

```python
def frequencies(words: Iterable[str]) -> dict[str, int]:
    result: dict[str, int] = {}
    for word in words:
        result[word] = result.get(word, 0) + 1
    return result
```


[Open full solution file](../practice/solutions.py#L54) · [Question](questions.md#p07)

## P08

**Stable priority order.** Stable sorting preserves relative order among equivalent keys. Comparing names as a tie-break would change the contract. Copy the sequence if the caller retains ownership of its original order. Use a key function with Python's stable `sorted`.

O(n log n) comparisons for ordinary stable merge-style sorting. Output storage is O(n).

```python
def order_jobs(jobs: list[tuple[int, str]]) -> list[tuple[int, str]]:
    return sorted(jobs, key=lambda job: job[0])
```


[Open full solution file](../practice/solutions.py#L62) · [Question](questions.md#p08)

## P09

**Strict numeric field.** A parser that accepts a numeric prefix alone would accept entries such as 1x. Check every relevant character or require the library parser to consume the full input, then check the application range. Use `re.fullmatch` to reject extra bytes and bound the decimal string without converting huge values.

O(n) time. Working space depends on the parser and string representation.

```python
def parse_field(text: str) -> int | None:
    if not re.fullmatch(r"-?[0-9]+", text):
        return None
    negative = text.startswith("-")
    digits = text.removeprefix("-").lstrip("0") or "0"
    if len(digits) > 5:
        return None
    value = int(digits) * (-1 if negative else 1)
    return value if -32768 <= value <= 32767 else None
```


[Open full solution file](../practice/solutions.py#L67) · [Question](questions.md#p09)

## P10

**Adjacent pairs.** The pair ending at position i has left element i-1 and right element i. The bounds ensure both exist. Every index other than zero yields exactly one pair.

O(n) time and O(n) output storage.

```python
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
```


[Open full solution file](../practice/solutions.py#L79) · [Question](questions.md#p10)

## P11

**Bounded counter.** With 0 <= count <= limit initially and an update allowed only when count < limit, every successful increment preserves the invariant. A rejection changes nothing. Store the count as an implementation attribute and expose a read-only `value` property.

O(1) time per increment and O(1) storage.

```python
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
```


[Open full solution file](../practice/solutions.py#L92) · [Question](questions.md#p11)

## P12

**Merge sorted runs.** Each step consumes exactly one item. When a run is exhausted, the other run's remainder is already ordered. Taking from the left at ties preserves conceptual identity across equal keys.

O(n+m) time and O(n+m) output storage.

```python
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
```


[Open full solution file](../practice/solutions.py#L111) · [Question](questions.md#p12)

## P13

**Lower bound.** When the midpoint is smaller, exclude it and everything before it. Otherwise it may be the answer, so move the upper boundary to it. The final empty interval has one insertion position.

O(log n) time and O(1) space.

```python
def lower_bound(values: list[int], key: int) -> int:
    low, high = 0, len(values)
    while low < high:
        middle = low + (high - low) // 2
        if values[middle] < key:
            low = middle + 1
        else:
            high = middle
    return low
```


[Open full solution file](../practice/solutions.py#L131) · [Question](questions.md#p13)

## P14

**Maximum subarray.** The best span ending here either starts here or extends the best span ending at the previous element. Compare both and track the best seen. Initializing from the first element preserves all-negative answers.

O(n) time and O(1) working storage.

```python
def max_subarray(values: list[int]) -> int:
    if not values:
        raise ValueError("expected a nonempty sequence")
    ending = best = values[0]
    for index in range(1, len(values)):
        value = values[index]
        ending = max(value, ending + value)
        best = max(best, ending)
    return best
```


[Open full solution file](../practice/solutions.py#L143) · [Question](questions.md#p14)

## P15

**Shortest unweighted path.** Breadth-first search handles all vertices at depth d before any at depth d+1. The first recorded distance is therefore minimal. Marking on discovery prevents duplication even in cycles.

O(V+E) time and O(V) additional storage.

```python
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
```


[Open full solution file](../practice/solutions.py#L155) · [Question](questions.md#p15)

## P16

**Balanced brackets.** The most recent unmatched opening must match the current closer. Failure occurs on an empty stack or wrong opener. Remaining openings at the end also mean failure.

O(n) time and O(n) worst-case storage.

```python
def balanced(text: str) -> bool:
    matches = {")": "(", "]": "[", "}": "{"}
    pending: list[str] = []
    for char in text:
        if char in "([{":
            pending.append(char)
        elif not pending or pending.pop() != matches.get(char):
            return False
    return not pending
```


[Open full solution file](../practice/solutions.py#L171) · [Question](questions.md#p16)

## P17

**Longest unique window.** Track the latest position of each character. Advance the left end only if the prior position is still within the current window. Never move the left boundary backward. A dictionary can map characters to the boundary after their latest occurrence.

O(n) time with constant alphabet storage for ASCII.

```python
def longest_unique(text: str) -> int:
    after: dict[str, int] = {}
    left = best = 0
    for right, char in enumerate(text):
        left = max(left, after.get(char, 0))
        best = max(best, right + 1 - left)
        after[char] = right + 1
    return best
```


[Open full solution file](../practice/solutions.py#L183) · [Question](questions.md#p17)

## P18

**Top frequencies.** Frequency descending and name ascending define a deterministic result independent of hash-table iteration order. Slicing or stopping at k leaves at most the requested number of keys.

O(n + u log u) expected time and O(u) storage for u distinct keys, excluding string comparison and hashing costs.

```python
def top_words(words: Iterable[str], k: int) -> list[str]:
    counts = Counter(words)
    return sorted(counts, key=lambda word: (-counts[word], word))[:k]
```


[Open full solution file](../practice/solutions.py#L194) · [Question](questions.md#p18)

## P19

**Merge closed intervals.** After sorting, the output is a list of ordered, non-overlapping intervals. Extend its final interval for overlapping input, preserving the larger end. Otherwise append a new interval.

O(n log n) time and O(n) output storage.

```python
def merge_intervals(intervals: Iterable[tuple[int, int]]) -> list[tuple[int, int]]:
    result: list[tuple[int, int]] = []
    for start, end in sorted(intervals):
        if not result or start > result[-1][1]:
            result.append((start, end))
        else:
            old_start, old_end = result[-1]
            result[-1] = old_start, max(old_end, end)
    return result
```


[Open full solution file](../practice/solutions.py#L200) · [Question](questions.md#p19)

## P20

**Least recently used cache.** Keep entries ordered from most recent to least recent, or the reverse if using an access-ordered map. Promotion changes recency but preserves count. Eviction ensures the visible cache holds at most its configured capacity when the operation returns. Use `OrderedDict.move_to_end` to promote a key and `popitem(last=False)` to evict the least recent.

O(1) expected time per operation using hashing and linked recency, with O(capacity) storage.

```python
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
```


[Open full solution file](../practice/solutions.py#L212) · [Question](questions.md#p20)
