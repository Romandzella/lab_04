"""Сортировки и поиск k-го элемента"""

from collections.abc import Callable
from typing import Any


def _with_keys[T](
    items: list[T], key: Callable[[T], Any] | None
) -> list[tuple[Any, T]]:
    """Вычисляет ключ каждого элемента один раз"""
    return [(item if key is None else key(item), item) for item in items]


def bubble_sort[T](items: list[T], *, key: Callable[[T], Any] | None = None) -> list[T]:
    """Стабильная пузырьковая сортировка, возвращает новый список"""
    result = _with_keys(items, key)
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for j in range(end):
            if result[j + 1][0] < result[j][0]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return [item for _, item in result]


def _merge[T](
    left: list[tuple[Any, T]], right: list[tuple[Any, T]]
) -> list[tuple[Any, T]]:
    """Сливает две отсортированные части, сохраняя порядок равных ключей"""
    result: list[tuple[Any, T]] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if right[j][0] < left[i][0]:
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def _merge_sort[T](items: list[tuple[Any, T]]) -> list[tuple[Any, T]]:
    if len(items) <= 1:
        return items
    middle = len(items) // 2
    left = _merge_sort(items[:middle])
    right = _merge_sort(items[middle:])
    return _merge(left, right)


def merge_sort[T](items: list[T], *, key: Callable[[T], Any] | None = None) -> list[T]:
    """Стабильная сортировка слиянием, возвращает новый список"""
    return [item for _, item in _merge_sort(_with_keys(items, key))]


def quickselect[T](items: list[T], k: int) -> T:
    """Возвращает k-й по возрастанию элемент, индексация с нуля"""
    if type(k) is not int:
        raise TypeError("k must be an integer")
    if not 0 <= k < len(items):
        raise IndexError("k is out of range")

    current = items.copy()
    while True:
        pivot = current[len(current) // 2]
        lower = []
        equal = []
        higher = []
        for item in current:
            if item < pivot:
                lower.append(item)
            elif pivot < item:
                higher.append(item)
            else:
                equal.append(item)
        if k < len(lower):
            current = lower
        elif k < len(lower) + len(equal):
            return equal[k - len(lower)]
        else:
            k -= len(lower) + len(equal)
            current = higher


def _digit_pass(items: list[int], minimum: int, place: int) -> list[int]:
    """Стабильно распределяет числа по одной цифре"""
    buckets: list[list[int]] = [[] for _ in range(10)]
    for item in items:
        digit = ((item - minimum) // place) % 10
        buckets[digit].append(item)
    return [item for bucket in buckets for item in bucket]


def radix_sort(items: list[int]) -> list[int]:
    """Поразрядная сортировка целых чисел, включая отрицательные"""
    if any(type(item) is not int for item in items):
        raise TypeError("radix_sort requires integers")
    if not items:
        return []
    result = items.copy()
    minimum = min(result)
    maximum = max(result) - minimum
    place = 1
    while place <= maximum:
        result = _digit_pass(result, minimum, place)
        place *= 10
    return result
