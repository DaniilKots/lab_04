import pytest

from package import (
    many_duplicates_list,
    nearly_sorted_list,
    random_list,
    reversed_list,
    sorted_list,
)

GENERATORS = [
    random_list,
    sorted_list,
    reversed_list,
    nearly_sorted_list,
    many_duplicates_list,
]


@pytest.mark.parametrize("generate", GENERATORS)
def test_same_seed(generate):
    assert generate(100, seed=7) == generate(100, seed=7)


@pytest.mark.parametrize("generate", GENERATORS)
def test_different_seeds(generate):
    assert generate(100, seed=1) != generate(100, seed=2)


@pytest.mark.parametrize("generate", GENERATORS)
@pytest.mark.parametrize("size", [0, 1, 100])
def test_size(generate, size):
    assert len(generate(size, seed=1)) == size


@pytest.mark.parametrize("generate", GENERATORS)
@pytest.mark.parametrize("size, error", [(-1, ValueError), (1.5, TypeError)])
def test_wrong_size(generate, size, error):
    with pytest.raises(error):
        generate(size)


def test_order():
    ascending = sorted_list(100, seed=3)
    assert ascending == sorted(ascending)
    descending = reversed_list(100, seed=3)
    assert descending == sorted(descending, reverse=True)


def test_nearly_sorted():
    original = sorted_list(100, seed=3)
    changed = nearly_sorted_list(100, seed=3)
    differences = sum(a != b for a, b in zip(original, changed))
    assert 0 < differences <= 10
    assert sorted(changed) == original


def test_many_duplicates():
    assert len(set(many_duplicates_list(100, seed=3))) <= 11
