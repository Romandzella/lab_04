"""Тесты сортировок и quickselect"""

from random import Random

import pytest

from algolab.sorting import bubble_sort, merge_sort, quickselect


@pytest.mark.parametrize("sort", [bubble_sort, merge_sort])
@pytest.mark.parametrize(
    "items", [[], [3], [1, 2, 3], [3, 2, 1], [2, 1, 2], [-3, 0, -1]]
)
def test_sorting_edge_cases(sort, items: list[int]) -> None:
    before = items.copy()
    result = sort(items)
    assert result == sorted(items)
    assert result is not items
    assert items == before


@pytest.mark.parametrize("sort", [bubble_sort, merge_sort])
def test_sorting_random_inputs(sort) -> None:
    rng = Random(42)
    for size in (10, 100, 1000):
        items = [rng.randint(-100, 100) for _ in range(size)]
        before = items.copy()
        assert sort(items) == sorted(before)
        assert items == before


@pytest.mark.parametrize("sort", [bubble_sort, merge_sort])
def test_key_and_stability(sort) -> None:
    items = [(2, "first"), (1, "A"), (2, "second"), (1, "B"), (2, "third")]
    expected = [(1, "A"), (1, "B"), (2, "first"), (2, "second"), (2, "third")]
    calls = []

    def key(item: tuple[int, str]) -> int:
        calls.append(item)
        return item[0]

    assert sort(items, key=key) == expected
    assert calls == items
    assert items[0] == (2, "first")
    with pytest.raises(TypeError):
        sort([1, "a"])


def test_quickselect() -> None:
    items = [4, -2, 1, 4, 0, -3]
    before = items.copy()
    for k, expected in enumerate(sorted(items)):
        assert quickselect(items, k) == expected
    assert items == before
    assert quickselect([2] * 100, 50) == 2
    for items, index in [([], 0), ([1], -1), ([1], 1)]:
        with pytest.raises(IndexError):
            quickselect(items, index)
    with pytest.raises(TypeError):
        quickselect([1], 0.5)
