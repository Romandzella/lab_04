"""Итеративное и рекурсивное вычисление чисел Фибоначчи"""


def _validate(n: int) -> None:
    """Проверяет номер числа Фибоначчи"""
    if type(n) is not int:
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be nonnegative")


def fibonacci_iterative(n: int) -> int:
    """Считает числа Фибоначчи от F(0) до F(n) в цикле"""
    _validate(n)
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fibonacci_recursive(n: int) -> int:
    """Считает число Фибоначчи по рекуррентной формуле"""
    _validate(n)
    if n < 2:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)
