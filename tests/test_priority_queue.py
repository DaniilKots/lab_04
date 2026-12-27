import random

import pytest

from package import EmptyQueueError, PriorityQueue


def test_order_by_priority():
    queue = PriorityQueue()
    for value in [5, -2, 3, 0, -2]:
        queue.push(value, value)
    assert [queue.pop() for _ in range(len(queue))] == [-2, -2, 0, 3, 5]


def test_equal_priority_keeps_insertion_order():
    queue = PriorityQueue()
    for item in ["a", "b", "c"]:
        queue.push(item, 1)
    assert [queue.pop(), queue.pop(), queue.pop()] == ["a", "b", "c"]


def test_peek_len_bool():
    queue = PriorityQueue()
    assert not queue
    assert len(queue) == 0
    queue.push({"task": 1}, 1)
    assert queue
    assert queue.peek() == {"task": 1}
    assert len(queue) == 1


@pytest.mark.parametrize("operation", ["pop", "peek"])
def test_empty_queue(operation):
    queue = PriorityQueue()
    with pytest.raises(EmptyQueueError):
        getattr(queue, operation)()


@pytest.mark.parametrize(
    "priority, error",
    [("1", TypeError), (None, TypeError), (float("nan"), ValueError)],
)
def test_wrong_priority(priority, error):
    queue = PriorityQueue()
    with pytest.raises(error):
        queue.push("a", priority)
    assert len(queue) == 0


def assert_heap_invariant(queue):
    heap = queue._heap
    for index in range(1, len(heap)):
        assert heap[(index - 1) // 2][:2] <= heap[index][:2]


def test_heap_invariant():
    rng = random.Random(2)
    queue = PriorityQueue()
    for _ in range(500):
        if queue and rng.random() < 0.4:
            queue.pop()
        else:
            queue.push("x", rng.randint(-10, 10))
        assert_heap_invariant(queue)
