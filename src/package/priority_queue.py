"""Очередь с приоритетом на двоичной куче."""

from .errors import EmptyQueueError


class PriorityQueue:
    """Очередь, в которой меньшее число означает больший приоритет.

    Элементы с равным приоритетом извлекаются в порядке добавления.
    """

    def __init__(self):
        self._heap = []
        self._counter = 0

    def push(self, item, priority):
        """Добавить элемент.

        Raises:
            TypeError: приоритет не int и не float.
            ValueError: приоритет равен NaN.
        """
        if not isinstance(priority, (int, float)):
            raise TypeError("приоритет должен быть числом")
        if priority != priority:
            raise ValueError("приоритет не может быть NaN")
        self._heap.append((priority, self._counter, item))
        self._counter += 1
        self._sift_up(len(self._heap) - 1)

    def pop(self):
        """Извлечь и вернуть следующий элемент.

        Raises:
            EmptyQueueError: очередь пуста.
        """
        if not self._heap:
            raise EmptyQueueError("извлечение из пустой очереди")
        last = self._heap.pop()
        if not self._heap:
            return last[2]
        item = self._heap[0][2]
        self._heap[0] = last
        self._sift_down(0)
        return item

    def peek(self):
        """Вернуть следующий элемент без извлечения.

        Raises:
            EmptyQueueError: очередь пуста.
        """
        if not self._heap:
            raise EmptyQueueError("просмотр пустой очереди")
        return self._heap[0][2]

    def __len__(self):
        return len(self._heap)

    def _less(self, first, second):
        return self._heap[first][:2] < self._heap[second][:2]

    def _swap(self, first, second):
        heap = self._heap
        heap[first], heap[second] = heap[second], heap[first]

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if not self._less(index, parent):
                return
            self._swap(index, parent)
            index = parent

    def _sift_down(self, index):
        size = len(self._heap)
        while True:
            child = 2 * index + 1
            if child >= size:
                return
            if child + 1 < size and self._less(child + 1, child):
                child += 1
            if not self._less(child, index):
                return
            self._swap(index, child)
            index = child
