import pytest

from package import CycleError, flatten_iterative, flatten_recursive

FUNCTIONS = [flatten_recursive, flatten_iterative]


@pytest.mark.parametrize("flatten", FUNCTIONS)
@pytest.mark.parametrize(
    "data, expected",
    [
        ([], []),
        ([1], [1]),
        ([1, [2, (3, [4])], 5], [1, 2, 3, 4, 5]),
        ([[], [[]], ()], []),
        (["ab", [-1, -1]], ["ab", -1, -1]),
    ],
)
def test_flatten(flatten, data, expected):
    assert flatten(data) == expected


@pytest.mark.parametrize("flatten", FUNCTIONS)
def test_repeated_sublist_is_not_a_cycle(flatten):
    part = [1, 2]
    assert flatten([part, part]) == [1, 2, 1, 2]


@pytest.mark.parametrize("flatten", FUNCTIONS)
@pytest.mark.parametrize("data", [None, 5, "abc", {1: 2}])
def test_wrong_type(flatten, data):
    with pytest.raises(TypeError):
        flatten(data)


@pytest.mark.parametrize("flatten", FUNCTIONS)
def test_cycle(flatten):
    data = [1]
    data.append([data])
    with pytest.raises(CycleError):
        flatten(data)


def test_deep_nesting():
    data = [1]
    for _ in range(100_000):
        data = [data]
    assert flatten_iterative(data) == [1]
    with pytest.raises(RecursionError):
        flatten_recursive(data)
