# Linear data structures in Python

Learn how Python stores and processes ordered data. Trace index shifts, node links, stack and queue operations, and a circular buffer before stepping through the runnable code.

A linear data structure organizes elements in one logical sequence. The items can be visited in order from a chosen starting position. A list gives access by index, a linked list connects nodes, and a stack or a queue defines which end you may change. Equal values can occupy distinct positions.

Separate the interface from the storage. FIFO defines a queue's behavior. Both `collections.deque` and a fixed-capacity array with wraparound indices can implement it. Their capacity and storage differ while the removal order is the same.

Use n for the number of elements and k for fixed buffer capacity. O(1) means the amount of work does not grow with n. An amortized bound spreads total work across many operations and allows an individual operation to be more expensive. Costs below assume constant-time comparison of two values.

## Run the examples

[Complete Python source](../guides/linear_structures.py) · [Tests](../guides/test_linear_structures.py)

```sh
python -m guides.linear_structures
```


### Expected output

```text
list / array: [10, 15, 30] [100, 107, 110]
singly reversed: [30, 20, 10]
doubly reversed traversal: ['C', 'A']
circular front: A | remaining: ['B', 'C']
stack vs queue: B A
deque: ('A', 'D', ['B', 'C'])
ring after wrap: ['B', 'C', 'D']
balanced brackets: True
sliding maxima: [7, 7, 8]
```


## 1. Dynamic lists and typed arrays

In CPython, a `list` uses a resizable contiguous array of references to objects. Indexing jumps directly to a slot. Inserting in the middle shifts later references one place right. Deleting from the middle shifts references left. Slicing creates a new list of references, so nested mutable values remain shared.

Appending usually occupies a spare slot. Expanding storage may move all existing references. When a dynamic array grows geometrically, the resizing work spreads over many appends. Doubling illustrates the proof: adding 1 + 2 + 4 + … up to the last resize gives a linear total, or amortized O(1) per append. CPython uses its own growth policy.

`array.array` stores fixed-type values compactly. A typecode chooses the representation, and `itemsize` reports bytes per element. `array('i')` uses the native C signed integer representation. A typed array can resize, and storing incompatible objects is an error. Define an explicit format when writing portable binary files.

### Trace the operation

```text
index       0   1   2   3
start      10  20  30
insert 15  10  15  20  30
pop(2)     10  15  30
```


### Code

```python
def sequence_examples() -> tuple[list[int], list[int]]:
    items = [10, 20, 30]
    items.insert(1, 15)    # Later positions move right.
    items.pop(2)           # Remove 20 and close its gap.
    readings = array("i", [100, 105, 110])
    readings[1] += 2      # A typed array stores only compatible C integers.
    return items, readings.tolist()
```


### How the code works

`insert(1, 15)` places `15` before old index 1 and moves `20` to index 2. `pop(2)` removes `20` and closes the gap. Appending at the end avoids shifting later positions.

`readings[1] += 2` reads `105` and stores `107` in the same position. `tolist()` builds a separate list for the demonstration.

## 2. Singly linked lists

A node stores a value and its `next` reference. The list tracks a head, tail, and count. Both endpoints are `None` when empty. In a nonempty list, `tail.next` is `None`, and the count equals the number of nodes reachable from the head.

Prepending gives the new node the old head as its successor. Appending with a stored tail links the old tail to the new node in O(1). To remove by value, scan with references to both the current and previous nodes. Their links determine how to reconnect the list once the first equal value is found.

Finding a position or value costs O(n) in the worst case. Even if you already hold a reference to a node, unlinking it can still require finding its predecessor.

### Trace the operation

```text
Before: head -> [10] -> [20] -> [30] -> None
After:  head -> [10] --------> [30] -> None
                              ^ tail
```


### Code

```python
@dataclass(slots=True, eq=False)
class _SinglyNode(Generic[T]):
    value: T
    next: "_SinglyNode[T] | None" = None


class SinglyLinkedList(Generic[T]):
    def __init__(self, values: Iterable[T] = ()) -> None:
        self._head: _SinglyNode[T] | None = None
        self._tail: _SinglyNode[T] | None = None
        self._size = 0
        for value in values:
            self.append(value)

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        current = self._head
        while current is not None:
            yield current.value
            current = current.next

    def prepend(self, value: T) -> None:
        node = _SinglyNode(value, self._head)
        self._head = node
        if self._tail is None:
            self._tail = node
        self._size += 1

    def append(self, value: T) -> None:
        node = _SinglyNode(value)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    def pop_front(self) -> T:
        node = self._head
        if node is None:
            raise IndexError("pop from empty linked list")
        self._head = node.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return node.value

    def remove_first(self, value: T) -> bool:
        previous = None
        current = self._head
        while current is not None and current.value != value:
            previous, current = current, current.next
        if current is None:
            return False
        if previous is None:
            self._head = current.next
        else:
            previous.next = current.next
        if current is self._tail:
            self._tail = previous
        self._size -= 1
        return True

    def reverse(self) -> None:
        current = self._head
        previous = None
        self._tail = self._head
        while current is not None:
            following = current.next    # Save the unprocessed suffix.
            current.next = previous     # Point back into the reversed prefix.
            previous, current = current, following
        self._head = previous
```


### How the code works

`remove_first` uses `is` to recognize the tail. Two different nodes can hold equal values while occupying distinct positions. Removing the only node clears both endpoints.

`reverse` preserves a reversed prefix and an untouched suffix. Save `following = current.next` before rewiring the current node. The last processed node becomes the head, and the old head becomes the tail. The method takes O(n) time and O(1) extra space.

## 3. Doubly linked lists

Each node stores both `previous` and `next`. If A and B are neighbors in that order, `A.next` is B and `B.previous` is A. The head has no predecessor and the tail has no successor.

Removing a middle node links its two neighbors to each other. Removing an endpoint updates an external head or tail reference. A singleton needs both changes. These two links enable O(1) removal once the node is known, with an extra reference per node.

### Trace the operation

```text
Before: None <- [A] <-> [B] <-> [C] -> None
After:  None <- [A] <---------> [C] -> None
                A.next = C, C.previous = A
```


### Code

```python
@dataclass(slots=True, eq=False)
class _DoublyNode(Generic[T]):
    value: T
    previous: "_DoublyNode[T] | None" = None
    next: "_DoublyNode[T] | None" = None


class DoublyLinkedList(Generic[T]):
    def __init__(self, values: Iterable[T] = ()) -> None:
        self._head: _DoublyNode[T] | None = None
        self._tail: _DoublyNode[T] | None = None
        for value in values:
            self.append(value)

    def __iter__(self) -> Iterator[T]:
        node = self._head
        while node is not None:
            yield node.value
            node = node.next

    def __reversed__(self) -> Iterator[T]:
        node = self._tail
        while node is not None:
            yield node.value
            node = node.previous

    def append(self, value: T) -> None:
        node = _DoublyNode(value, previous=self._tail)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node

    def append_left(self, value: T) -> None:
        node = _DoublyNode(value, next=self._head)
        if self._head is None:
            self._tail = node
        else:
            self._head.previous = node
        self._head = node

    def _unlink(self, node: _DoublyNode[T]) -> T:
        before, after = node.previous, node.next
        if before is None:
            self._head = after
        else:
            before.next = after
        if after is None:
            self._tail = before
        else:
            after.previous = before
        node.previous = node.next = None
        return node.value

    def pop(self) -> T:
        if self._tail is None:
            raise IndexError("pop from empty doubly linked list")
        return self._unlink(self._tail)

    def pop_left(self) -> T:
        if self._head is None:
            raise IndexError("pop from empty doubly linked list")
        return self._unlink(self._head)

    def remove_first(self, value: T) -> bool:
        node = self._head
        while node is not None:
            if node.value == value:
                self._unlink(node)
                return True
            node = node.next
        return False
```


### How the code works

`_unlink` saves both neighbors and then updates their links. `pop`, `pop_left`, and `remove_first` share that code. Removal by value still incurs a scan.

`__reversed__` starts at the tail and follows `previous`. Checking both directions after an unlink can reveal a one-sided update.

## 4. Circular linked lists

The last node is `tail`, and `tail.next` identifies the head. A singleton points to itself. Following links in a nonempty circular list never reaches `None`, so the example yields exactly the recorded number of nodes.

Append inserts a node between the current tail and head, then records the new tail. Removing the front reconnects the tail to the second node. If the head and tail are the same, removal clears the tail. A circular list is useful when a sequence of turns repeatedly returns to the first item.

### Trace the operation

```text
Empty: tail = None
One:   tail -> [A] --next--> [A]
Three: tail -> [C] -> [A] -> [B] -> [C] ...
                    ^ head
```


### Code

```python
class CircularLinkedList(Generic[T]):
    """A circular singly linked list with a tail and explicit length."""

    def __init__(self) -> None:
        self._tail: _SinglyNode[T] | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        if self._tail is None:
            return
        node = self._tail.next
        for _ in range(self._size):
            assert node is not None
            yield node.value
            node = node.next

    def append(self, value: T) -> None:
        node = _SinglyNode(value)
        if self._tail is None:
            node.next = node       # A one-node ring points back to itself.
        else:
            node.next = self._tail.next
            self._tail.next = node
        self._tail = node
        self._size += 1

    def pop_front(self) -> T:
        if self._tail is None:
            raise IndexError("pop from empty circular list")
        head = self._tail.next
        assert head is not None
        if head is self._tail:
            self._tail = None
        else:
            self._tail.next = head.next
        head.next = None
        self._size -= 1
        return head.value
```


### How the code works

`append` changes at most two links. `pop_front` handles the last item with an identity check and detaches the removed node. Both take O(1) time.

Public iteration presents a finite sequence from head to tail, while the internal links form a cycle. The ring queue later in the guide wraps array indexes instead.

## 5. Stacks: last in, first out (LIFO)

A stack has one active end, called the top. `push` adds there, `peek` reads the top without changing it, and `pop` removes and returns it. The most recently added item still in the stack leaves first. Undo histories, depth-first traversal, and delimiter matching use this order.

In Python, `list.append()` and `list.pop()` use the right end and have amortized O(1) cost. Peeking is O(1). Using `insert(0, x)` or `pop(0)` instead shifts later elements.

### Trace the operation

```text
push A  [A]      top A
push B  [A, B]   top B
peek    [A, B]   returns B
pop     [A]      returns B
```


### Code

```python
class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def __len__(self) -> int:
        return len(self._items)

    def push(self, value: T) -> None:
        self._items.append(value)

    def peek(self) -> T:
        if not self._items:
            raise IndexError("peek into empty stack")
        return self._items[-1]

    def pop(self) -> T:
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()
```


### How the code works

`self._items[-1]` reads the top. `pop()` reads and removes it. Both explicitly raise `IndexError` when empty.

The wrapper exposes only stack operations. A caller relying on LIFO can use it without knowing which container stores the elements.

## 6. Queues: first in, first out (FIFO)

A queue adds at the rear and removes at the front. An item accepted earlier stays ahead of later arrivals. Queues are used in breadth-first search, scheduling, and work buffers.

`collections.deque` supports efficient append and pop at either end. By contrast, `list.pop(0)` shifts all later references. Removing n items that way moves about `(n-1) + (n-2) + … + 1` references, or O(n²) total.

### Trace the operation

```text
enqueue A   [A]     front A  rear A
enqueue B   [A, B]  front A  rear B
dequeue     [B]     returns A
enqueue C   [B, C]  front B  rear C
```


### Code

```python
class Queue(Generic[T]):
    def __init__(self) -> None:
        self._items: deque[T] = deque()

    def __len__(self) -> int:
        return len(self._items)

    def enqueue(self, value: T) -> None:
        self._items.append(value)

    def peek(self) -> T:
        if not self._items:
            raise IndexError("peek into empty queue")
        return self._items[0]

    def dequeue(self) -> T:
        if not self._items:
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()
```


### How the code works

`enqueue` calls `append`. `dequeue` calls `popleft`. Both have O(1) end cost with a deque.

An empty queue raises `IndexError`. `None` remains a valid item. For coordination between threads, use `queue.Queue` when you need blocking operations or task-completion tracking.

## 7. Double-ended queues (deques)

A deque allows addition and removal at both ends. Use `append` and `pop` on the right, and `appendleft` and `popleft` on the left. Locations near an end are cheap to access; indexing the middle may take O(n). Choose a list for repeated random indexing.

`deque(maxlen=k)` automatically discards from the opposite end when a full deque receives another append. An overflowing `insert` raises `IndexError`. Use a bounded deque for recent history, or an explicitly checked buffer when full capacity should reject new data.

### Trace the operation

```text
start       [B, C]
appendleft  [A, B, C]
append      [A, B, C, D]
popleft     [B, C, D]  returns A
pop         [B, C]     returns D
```


### Code

```python
def deque_example() -> tuple[str, str, list[str]]:
    pending = deque(["B", "C"])
    pending.appendleft("A")
    pending.append("D")
    return pending.popleft(), pending.pop(), list(pending)
```


### How the code works

The tuple expression first removes A on the left, then removes D on the right, then snapshots the remainder. The result is `('A', 'D', ['B', 'C'])`.

The sliding-window exercise uses both ends. The front holds the best remaining candidate, and obsolete candidates are removed from the back.

## 8. Circular queue and ring-buffer indexing

Store k slots, a front index, and a count. The oldest item is at `front` when nonempty. A new item goes to `(front + size) % k`. Dequeue updates the front to `(front + 1) % k`. Modulo wraps an index back to zero after it passes the last slot.

The count distinguishes empty (`size == 0`) from full (`size == k`). Capacity one needs no special case. Occupancy comes from the count and front, allowing `None` to be a real element. A full write raises `OverflowError`, and an empty read raises `IndexError`.

Each enqueue or dequeue touches one slot and a fixed number of variables. Operations take O(1) time and the allocation uses O(k) slots. Logical iteration visits n queued items in O(n).

### Trace the operation

```text
capacity = 3      slots 0,1,2    front  size   FIFO order
fill A,B,C        [A, B, C]        0     3     A, B, C
dequeue A         [_, B, C]        1     2     B, C
enqueue D         [D, B, C]        1     3     B, C, D
                  write index = (1 + 2) % 3 = 0
```


### Code

```python
class RingQueue(Generic[T]):
    """A fixed-capacity array-backed FIFO queue."""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._slots: list[T | None] = [None] * capacity
        self._front = 0
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        for offset in range(self._size):
            index = (self._front + offset) % len(self._slots)
            yield cast(T, self._slots[index])

    def enqueue(self, value: T) -> None:
        capacity = len(self._slots)
        if self._size == capacity:
            raise OverflowError("ring queue is full")
        write_at = (self._front + self._size) % capacity
        self._slots[write_at] = value
        self._size += 1

    def peek(self) -> T:
        if self._size == 0:
            raise IndexError("peek into empty ring queue")
        return cast(T, self._slots[self._front])

    def dequeue(self) -> T:
        value = self.peek()
        self._slots[self._front] = None   # Drop the queue's reference.
        self._front = (self._front + 1) % len(self._slots)
        self._size -= 1
        return value
```


### How the code works

`dequeue` calls `peek` to validate emptiness and save the front item. Clearing its slot releases the queue's reference. The saved object is returned to the caller.

`__iter__` computes each occupied slot from its logical offset. `cast` tells a static type checker the slot contains a queued T. It makes no runtime conversion.

## Complexity comparison

| Need | Structure | Key costs |
| --- | --- | --- |
| Random indexing and append | Python list | Index O(1), append amortized O(1), middle insert/delete O(n) |
| Compact fixed-type numeric values | array.array | Index O(1), middle insert/delete O(n) |
| Forward traversal and node-based changes | Singly linked list | Prepend, append with tail, and pop front O(1), search O(n) |
| Both traversal directions and known-node removal | Doubly linked list | End operations and known-node unlink O(1), search O(n) |
| A logical head whose predecessor is the tail | Circular linked list | Append and pop front O(1), traversal O(n) |
| Newest item first | Stack backed by list | Push/pop amortized O(1), peek O(1) |
| Oldest item first | Queue backed by deque | Enqueue/dequeue O(1), front peek O(1) |
| Efficient changes at either end | collections.deque | End operations O(1), middle indexing O(n) worst case |
| Fixed capacity and predictable storage | Array-backed ring queue | Enqueue/dequeue O(1), O(k) slots |

## Worked practice

### 1. Match nested brackets with a stack

Given a string containing only parentheses, square brackets, and curly braces, decide whether every bracket is correctly matched and nested.

**Test cases** `([]{})` is valid, `([)]` is invalid, and the empty string is valid.

<details><summary>Hint</summary>

Keep a stack of unmatched opening brackets. Which unmatched opening must a closer match?

</details>

<details><summary>Worked solution</summary>

The stack contains the unclosed openings in arrival order. A closer must match the most recent opening. Reject if the stack is empty, the opening differs, or an unsupported character appears. The stack must finish empty. O(n) time and O(n) worst-case extra space.

```python
def balanced_brackets(text: str) -> bool:
    """Return whether a string containing only bracket characters is balanced."""
    matching = {")": "(", "]": "[", "}": "{"}
    openings: Stack[str] = Stack()
    for character in text:
        if character in "([{":
            openings.push(character)
        elif character not in matching or len(openings) == 0:
            return False
        elif openings.pop() != matching[character]:
            return False
    return len(openings) == 0
```

</details>

### 2. Reverse a singly linked list in place

Reverse existing links without allocating a second list or modifying node values.

**Test cases** `[1, 2, 3]` becomes `[3, 2, 1]`. Singleton and empty lists stay unchanged.

<details><summary>Hint</summary>

Save the next node before turning the current node back toward the reversed prefix.

</details>

<details><summary>Worked solution</summary>

Start with an empty reversed prefix. Each iteration saves the unprocessed suffix, links the current node to the prefix, and advances both references. The old head is the new tail, and the final prefix head is the new head. O(n) time and O(1) extra space.

```python
def reverse(self) -> None:
    current = self._head
    previous = None
    self._tail = self._head
    while current is not None:
        following = current.next    # Save the unprocessed suffix.
        current.next = previous     # Point back into the reversed prefix.
        previous, current = current, following
    self._head = previous
```

</details>

### 3. Implement a FIFO queue using two stacks

Use only stack-end operations to implement enqueue and dequeue.

**Test cases** Enqueue A and B, dequeue A, enqueue C, then dequeue B and C. The next dequeue raises `IndexError`.

<details><summary>Hint</summary>

Reversing the incoming stack brings its oldest item to the top of a second stack.

</details>

<details><summary>Worked solution</summary>

New items always enter the incoming stack. Dequeue uses the outgoing stack while it has items. Move incoming items only when the outgoing stack is empty, so later arrivals cannot jump ahead. A transfer takes O(n), but each item moves between stacks once. Both operations cost amortized O(1), using O(n) storage.

```python
class TwoStackQueue(Generic[T]):
    def __init__(self) -> None:
        self._incoming: list[T] = []
        self._outgoing: list[T] = []

    def enqueue(self, value: T) -> None:
        self._incoming.append(value)

    def dequeue(self) -> T:
        if not self._outgoing:
            while self._incoming:
                self._outgoing.append(self._incoming.pop())
        if not self._outgoing:
            raise IndexError("dequeue from empty queue")
        return self._outgoing.pop()
```

</details>

### 4. Find a sliding-window maximum with a deque

For each window of width w, report its maximum without scanning every element of every window.

**Test cases** `[4, 2, 7, 3, 8]`, width 3, yields `[7, 7, 8]`. Width 1 returns all original values.

<details><summary>Hint</summary>

Track indexes in decreasing order of represented value. Remove expired indexes from the front.

</details>

<details><summary>Worked solution</summary>

Discard front indexes at or before `right - width`. Remove no-longer-useful back candidates before appending the new index. A later index with equal or greater value expires later, so the old candidate cannot become the best choice. The front names the maximum. Each index enters and leaves at most once. O(n) time and O(w) space, excluding output.

```python
def sliding_maximum(values: list[int], width: int) -> list[int]:
    if not 1 <= width <= len(values):
        raise ValueError("width must be between 1 and the input length")
    candidates: deque[int] = deque()
    maxima = []
    for right, value in enumerate(values):
        while candidates and candidates[0] <= right - width:
            candidates.popleft()
        while candidates and values[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(right)
        if right + 1 >= width:
            maxima.append(values[candidates[0]])
    return maxima
```

</details>

## Verify the examples

```sh
python -m guides.test_linear_structures
```


## References

- [Python tutorial: Lists as stacks and queues](https://docs.python.org/3.11/tutorial/datastructures.html)
- [Python library reference: collections.deque](https://docs.python.org/3.11/library/collections.html#collections.deque)
- [Python library reference: array.array](https://docs.python.org/3.11/library/array.html)
