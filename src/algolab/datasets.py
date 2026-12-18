"""Генерация наборов для сортировки"""

from enum import StrEnum
from random import Random


class DatasetKind(StrEnum):
    RANDOM = "random"
    SORTED = "sorted"
    REVERSE = "reverse"
    NEARLY_SORTED = "nearly_sorted"
    DUPLICATES = "duplicates"


def generate_dataset(
    size: int, kind: str = "random", *, seed: int | None = None
) -> list[int]:
    """Создаёт набор указанного размера без изменения глобального random"""
    if type(size) is not int or size < 0:
        raise ValueError("size must be a nonnegative integer")
    kind = DatasetKind(kind)
    rng = Random(seed)
    if kind == DatasetKind.RANDOM:
        return [rng.randint(-size, size) for _ in range(size)]
    if kind == DatasetKind.SORTED:
        return list(range(size))
    if kind == DatasetKind.REVERSE:
        return list(range(size - 1, -1, -1))
    if kind == DatasetKind.DUPLICATES:
        return [rng.randint(-2, 2) for _ in range(size)]

    result = list(range(size))
    if size >= 2:
        for _ in range(max(1, size // 20)):
            i, j = rng.sample(range(size), 2)
            result[i], result[j] = result[j], result[i]
    return result
