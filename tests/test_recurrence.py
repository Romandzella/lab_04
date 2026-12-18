"""Тесты обеих версий вычисления Фибоначчи"""

import pytest

from algolab.recurrence import fibonacci_iterative, fibonacci_recursive


@pytest.mark.parametrize(("n", "expected"), [(0, 0), (1, 1), (2, 1), (7, 13), (10, 55)])
def test_iterative_and_recursive_fibonacci(n: int, expected: int) -> None:
    assert fibonacci_iterative(n) == fibonacci_recursive(n) == expected


@pytest.mark.parametrize("fibonacci", [fibonacci_iterative, fibonacci_recursive])
def test_fibonacci_invalid_input(fibonacci) -> None:
    with pytest.raises(ValueError):
        fibonacci(-1)
    for n in (1.5, "1", True):
        with pytest.raises(TypeError):
            fibonacci(n)


def test_large_iterative_fibonacci() -> None:
    assert fibonacci_iterative(100) == 354224848179261915075
