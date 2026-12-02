"""Boundary and reference-model checks for the linear structures guide."""
from collections import deque
import random
import sys
import unittest

from guides.linear_structures import (
    CircularLinkedList,
    DoublyLinkedList,
    Queue,
    RingQueue,
    SinglyLinkedList,
    Stack,
    TwoStackQueue,
    balanced_brackets,
    deque_example,
    sequence_examples,
    sliding_maximum,
)


class LinearStructuresTests(unittest.TestCase):
    def test_standard_library_examples(self):
        self.assertEqual(sequence_examples(), ([10, 15, 30], [100, 107, 110]))
        self.assertEqual(deque_example(), ("A", "D", ["B", "C"]))

    def test_singly_linked_list(self):
        values = SinglyLinkedList[int]()
        values.reverse()
        with self.assertRaises(IndexError):
            values.pop_front()
        values.prepend(1)
        values.append(2)
        values.append(2)
        self.assertTrue(values.remove_first(2))
        self.assertFalse(values.remove_first(100))
        values.reverse()
        values.append(3)
        self.assertEqual((len(values), list(values)), (3, [2, 1, 3]))
        self.assertTrue(values.remove_first(3))
        self.assertEqual(values.pop_front(), 2)
        self.assertTrue(values.remove_first(1))
        self.assertEqual((len(values), list(values)), (0, []))
        values.append(7)
        values.reverse()
        self.assertEqual(values.pop_front(), 7)

    def test_doubly_linked_list(self):
        values = DoublyLinkedList(["B", "C", "D"])
        values.append_left("A")
        self.assertTrue(values.remove_first("C"))
        self.assertEqual(list(values), ["A", "B", "D"])
        self.assertEqual(list(reversed(values)), ["D", "B", "A"])
        self.assertEqual(values.pop(), "D")
        self.assertEqual(values.pop_left(), "A")
        self.assertTrue(values.remove_first("B"))
        self.assertFalse(values.remove_first("A"))
        with self.assertRaises(IndexError):
            values.pop_left()
        with self.assertRaises(IndexError):
            values.pop()
        values.append_left("E")
        self.assertEqual(values.pop(), "E")
        self.assertEqual(list(reversed(values)), [])

    def test_circular_linked_list(self):
        values = CircularLinkedList[int]()
        self.assertEqual(list(values), [])
        with self.assertRaises(IndexError):
            values.pop_front()
        values.append(1)
        self.assertEqual(list(values), [1])
        values.append(2)
        values.append(3)
        self.assertEqual(values.pop_front(), 1)
        values.append(4)
        self.assertEqual((len(values), list(values)), (3, [2, 3, 4]))
        self.assertEqual([values.pop_front() for _ in range(3)], [2, 3, 4])
        values.append(5)
        self.assertEqual(values.pop_front(), 5)

    def test_stack_and_queue_order(self):
        stack = Stack()
        queue = Queue()
        for item in (None, "B", "C"):
            stack.push(item)
            queue.enqueue(item)
        self.assertEqual(stack.peek(), "C")
        self.assertIsNone(queue.peek())
        self.assertEqual([stack.pop() for _ in range(3)], ["C", "B", None])
        self.assertEqual([queue.dequeue() for _ in range(3)], [None, "B", "C"])
        for empty_operation in (stack.peek, stack.pop, queue.peek, queue.dequeue):
            with self.assertRaises(IndexError):
                empty_operation()

    def test_ring_against_reference(self):
        with self.assertRaises(ValueError):
            RingQueue(0)
        randomizer = random.Random(6)
        for capacity in (1, 2, 5):
            ring = RingQueue(capacity)
            expected = deque()
            for _ in range(300):
                if randomizer.choice((True, False)):
                    value = randomizer.choice((None, 0, 5, 9))
                    if len(expected) == capacity:
                        with self.assertRaises(OverflowError):
                            ring.enqueue(value)
                    else:
                        ring.enqueue(value)
                        expected.append(value)
                elif expected:
                    self.assertEqual(ring.peek(), expected[0])
                    self.assertEqual(ring.dequeue(), expected.popleft())
                else:
                    with self.assertRaises(IndexError):
                        ring.dequeue()
                self.assertEqual(len(ring), len(expected))
                self.assertEqual(list(ring), list(expected))

    def test_bracket_nesting(self):
        for text in ("", "[]", "([]{})", "{([])}"):
            self.assertTrue(balanced_brackets(text))
        for text in ("(", "]", "([)]", "(a)", "{}["):
            self.assertFalse(balanced_brackets(text))

    def test_two_stack_queue_transfers_only_when_needed(self):
        queue = TwoStackQueue()
        queue.enqueue("A")
        queue.enqueue("B")
        self.assertEqual(queue.dequeue(), "A")
        queue.enqueue("C")
        self.assertEqual(queue.dequeue(), "B")
        self.assertEqual(queue.dequeue(), "C")
        with self.assertRaises(IndexError):
            queue.dequeue()

    def test_window_against_direct_scan(self):
        generator = random.Random(8)
        for length in range(1, 18):
            items = [generator.randrange(-5, 6) for _ in range(length)]
            for width in range(1, length + 1):
                expected = [max(items[i:i + width]) for i in range(length - width + 1)]
                self.assertEqual(sliding_maximum(items, width), expected)
        for values, width in (([], 1), ([1], 0), ([1], 2)):
            with self.assertRaises(ValueError):
                sliding_maximum(values, width)


if __name__ == "__main__":
    unittest.main(testRunner=unittest.TextTestRunner(stream=sys.stdout))
