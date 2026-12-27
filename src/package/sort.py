"""Сортировка выбором и пирамидальная сортировка."""


def selection_sort(data):
    """Вернуть новый список, отсортированный выбором по возрастанию.

    Raises:
        TypeError: data не список или элементы нельзя сравнить.
    """
    result = _copy_list(data)
    for start in range(len(result) - 1):
        smallest = start
        for index in range(start + 1, len(result)):
            if result[index] < result[smallest]:
                smallest = index
        result[start], result[smallest] = result[smallest], result[start]
    return result


def heap_sort(data):
    """Вернуть новый список, отсортированный кучей по возрастанию.

    Raises:
        TypeError: data не список или элементы нельзя сравнить.
    """
    result = _copy_list(data)
    size = len(result)
    for root in range(size // 2 - 1, -1, -1):
        _sift_down(result, root, size)
    for end in range(size - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        _sift_down(result, 0, end)
    return result


def _copy_list(data):
    if not isinstance(data, list):
        raise TypeError("ожидается список")
    return data.copy()


def _sift_down(heap, root, size):
    """Опустить элемент root в max-куче из первых size элементов."""
    while True:
        child = 2 * root + 1
        if child >= size:
            return
        if child + 1 < size and heap[child] < heap[child + 1]:
            child += 1
        if not heap[root] < heap[child]:
            return
        heap[root], heap[child] = heap[child], heap[root]
        root = child
