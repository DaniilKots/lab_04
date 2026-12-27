import math
import random

import pytest

from package import heap_sort, selection_sort

SORTS = [selection_sort, heap_sort]


@pytest.mark.parametrize("sort", SORTS)
@pytest.mark.parametrize(
    "data",
    [
        [],
        [1],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [2, 1, 2, 1, 2],
        [-5, 3, -1, 0, -5],
        [2.5, -1.5, 0],
    ],
)
def test_sort_cases(sort, data):
    assert sort(data) == sorted(data)


@pytest.mark.parametrize("sort", SORTS)
def test_random_arrays(sort):
    rng = random.Random(1)
    for _ in range(200):
        data = [rng.randint(-50, 50) for _ in range(rng.randint(0, 60))]
        assert sort(data) == sorted(data)


@pytest.mark.parametrize("sort", SORTS)
def test_input_is_not_changed(sort):
    data = [3, 1, 2]
    result = sort(data)
    assert data == [3, 1, 2]
    assert result is not data


@pytest.mark.parametrize("sort", SORTS)
@pytest.mark.parametrize("data", [(2, 1), "ba", None, [1, "a"]])
def test_wrong_type(sort, data):
    with pytest.raises(TypeError):
        sort(data)


class Counted:
    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        Counted.comparisons += 1
        return self.value < other.value


@pytest.mark.parametrize("data", [range(1000), range(1000, 0, -1), [7] * 1000])
def test_heap_sort_comparisons(data):
    Counted.comparisons = 0
    heap_sort([Counted(value) for value in data])
    assert Counted.comparisons <= 3 * 1000 * math.log2(1000)
