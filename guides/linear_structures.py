"""Educational linear data structures for Python 3.11 and later."""
from array import array
from collections import deque
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from typing import Generic, TypeVar, cast

T = TypeVar("T")


# sequences
def sequence_examples() -> tuple[list[int], list[int]]:
    items = [10, 20, 30]
    items.insert(1, 15)    # Later positions move right.
    items.pop(2)           # Remove 20 and close its gap.
    readings = array("i", [100, 105, 110])
    readings[1] += 2      # A typed array stores only compatible C integers.
    return items, readings.tolist()


# singly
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


# doubly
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


# circular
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


# stack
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


# queue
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


# deque
def deque_example() -> tuple[str, str, list[str]]:
    pending = deque(["B", "C"])
    pending.appendleft("A")
    pending.append("D")
    return pending.popleft(), pending.pop(), list(pending)


# ring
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


# brackets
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


# two-stacks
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


# window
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


# walkthrough
def main() -> None:
    items, readings = sequence_examples()
    print("list / array:", items, readings)
    linked = SinglyLinkedList([10, 20, 30])
    linked.reverse()
    print("singly reversed:", list(linked))
    doubly = DoublyLinkedList(["A", "B", "C"])
    doubly.remove_first("B")
    print("doubly reversed traversal:", list(reversed(doubly)))
    circular: CircularLinkedList[str] = CircularLinkedList()
    for value in ("A", "B", "C"):
        circular.append(value)
    print("circular front:", circular.pop_front(), "| remaining:", list(circular))
    stack: Stack[str] = Stack()
    queue: Queue[str] = Queue()
    for value in ("A", "B"):
        stack.push(value)
        queue.enqueue(value)
    print("stack vs queue:", stack.pop(), queue.dequeue())
    print("deque:", deque_example())
    ring: RingQueue[str] = RingQueue(3)
    for value in ("A", "B", "C"):
        ring.enqueue(value)
    ring.dequeue()
    ring.enqueue("D")
    print("ring after wrap:", list(ring))
    print("balanced brackets:", balanced_brackets("([]{})"))
    print("sliding maxima:", sliding_maximum([4, 2, 7, 3, 8], 3))


if __name__ == "__main__":
    main()
