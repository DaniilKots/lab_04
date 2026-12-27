"""Генераторы наборов целых чисел.

Все функции принимают размер и seed. Одинаковый seed даёт одинаковый набор.
При отрицательном размере возникает ValueError, при нецелом TypeError.
"""

import random

from .constants import DUPLICATE_LIMIT, MAX_STEP, SWAP_DIVISOR, VALUE_LIMIT


def random_list(size, seed=None):
    """Случайные числа от -10000 до 10000."""
    _check_size(size)
    rng = random.Random(seed)
    return [rng.randint(-VALUE_LIMIT, VALUE_LIMIT) for _ in range(size)]


def sorted_list(size, seed=None):
    """Числа по неубыванию."""
    _check_size(size)
    rng = random.Random(seed)
    value = rng.randint(-size, 0)
    result = []
    for _ in range(size):
        value += rng.randint(0, MAX_STEP)
        result.append(value)
    return result


def reversed_list(size, seed=None):
    """Числа по невозрастанию."""
    return sorted_list(size, seed)[::-1]


def nearly_sorted_list(size, seed=None):
    """Отсортированный набор, в котором переставлено около 5% пар."""
    result = sorted_list(size, seed)
    if size < 2:
        return result
    rng = random.Random(seed)
    for _ in range(max(1, size // SWAP_DIVISOR)):
        first, second = rng.sample(range(size), 2)
        result[first], result[second] = result[second], result[first]
    return result


def many_duplicates_list(size, seed=None):
    """Случайные числа от -5 до 5."""
    _check_size(size)
    rng = random.Random(seed)
    return [rng.randint(-DUPLICATE_LIMIT, DUPLICATE_LIMIT) for _ in range(size)]


def _check_size(size):
    if not isinstance(size, int):
        raise TypeError("размер должен быть целым числом")
    if size < 0:
        raise ValueError("размер не может быть отрицательным")
