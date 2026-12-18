"""Тесты внешней и поразрядной сортировок"""

from pathlib import Path

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from algolab.external import external_sort
from algolab.sorting import _digit_pass, radix_sort


@settings(derandomize=True, database=None, deadline=None)
@given(st.lists(st.integers(min_value=-100000, max_value=100000), max_size=100))
def test_radix_properties(items: list[int]) -> None:
    before = items.copy()
    assert radix_sort(items) == sorted(before)
    assert items == before


@settings(derandomize=True, database=None, deadline=None)
@given(st.lists(st.integers(min_value=-1000, max_value=1000), min_size=1, max_size=50))
def test_radix_digit_invariant(items: list[int]) -> None:
    minimum = min(items)
    result = items.copy()
    for place in (1, 10, 100, 1000):
        result = _digit_pass(result, minimum, place)
        # После прохода порядок определяется всеми уже обработанными цифрами
        assert result == sorted(items, key=lambda x, p=place: (x - minimum) % (p * 10))


def test_radix_invalid_type() -> None:
    with pytest.raises(TypeError):
        radix_sort([1, 2.5])


@pytest.mark.parametrize("items", [[], [42], [6, -1, 2, -4, 0, 2, 1, 8, 2]])
def test_external_sort(tmp_path: Path, items: list[int]) -> None:
    source = tmp_path / "source.txt"
    output = tmp_path / "sorted.txt"
    source.write_text("".join(f"{item}\n" for item in items), encoding="utf-8")
    before = source.read_bytes()
    external_sort(source, output, chunk_size=2)
    assert [int(line) for line in output.read_text().splitlines()] == sorted(items)
    assert source.read_bytes() == before


def test_external_invalid_input(tmp_path: Path) -> None:
    source = tmp_path / "broken.txt"
    output = tmp_path / "sorted.txt"
    source.write_text("3\n2\ninvalid\n", encoding="utf-8")
    output.write_text("previous\n", encoding="utf-8")
    with pytest.raises(ValueError):
        external_sort(source, output, chunk_size=1)
    assert output.read_text(encoding="utf-8") == "previous\n"
    with pytest.raises(ValueError):
        external_sort(source, output, chunk_size=0)
