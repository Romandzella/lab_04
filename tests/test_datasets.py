"""Тесты видов наборов и seed"""

import random

import pytest

from algolab.datasets import DatasetKind, generate_dataset


@pytest.mark.parametrize("kind", list(DatasetKind))
def test_dataset_sizes_and_seed(kind: str) -> None:
    state = random.getstate()
    assert generate_dataset(0, kind, seed=10) == []
    assert len(generate_dataset(1, kind, seed=10)) == 1
    first = generate_dataset(100, kind, seed=10)
    assert len(first) == 100
    assert first == generate_dataset(100, kind, seed=10)
    assert random.getstate() == state


@pytest.mark.parametrize("kind", ["random", "nearly_sorted", "duplicates"])
def test_different_seeds(kind: str) -> None:
    assert generate_dataset(100, kind, seed=10) != generate_dataset(100, kind, seed=20)


def test_dataset_contents() -> None:
    assert generate_dataset(5, "sorted") == [0, 1, 2, 3, 4]
    assert generate_dataset(5, "reverse") == [4, 3, 2, 1, 0]
    nearly = generate_dataset(100, "nearly_sorted", seed=10)
    assert sorted(nearly) == list(range(100))
    assert 0 < sum(i != value for i, value in enumerate(nearly)) <= 10
    assert len(set(generate_dataset(100, "duplicates", seed=10))) <= 5
    with pytest.raises(ValueError):
        generate_dataset(-1)
    with pytest.raises(ValueError):
        generate_dataset(10, "unknown")
