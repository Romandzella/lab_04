"""Замеры времени сортировок и CSV-отчёт"""

import csv
from collections.abc import Callable, Iterable
from dataclasses import asdict, dataclass
from io import StringIO
from statistics import median
from time import perf_counter

from algolab.datasets import DatasetKind, generate_dataset
from algolab.sorting import bubble_sort, merge_sort

SORTS: dict[str, Callable[[list[int]], list[int]]] = {
    "bubble": bubble_sort,
    "merge": merge_sort,
}


@dataclass(frozen=True)
class BenchmarkResult:
    algorithm: str
    kind: str
    size: int
    repeats: int
    seed: int
    median_seconds: float


def benchmark(
    sizes: Iterable[int] = (100, 1000, 10000),
    *,
    repeats: int = 5,
    seed: int = 42,
) -> list[BenchmarkResult]:
    """Сравнивает обе сортировки на одинаковых независимых входах"""
    if type(repeats) is not int or repeats < 5:
        raise ValueError("benchmark requires at least 5 repeats")
    results = []
    for size in sizes:
        for kind in DatasetKind:
            original = generate_dataset(size, kind, seed=seed)
            for name, sort in SORTS.items():
                times = []
                for _ in range(repeats):
                    data = original.copy()
                    start = perf_counter()
                    result = sort(data)
                    times.append(perf_counter() - start)
                    del result
                results.append(
                    BenchmarkResult(
                        name, kind.value, size, repeats, seed, median(times)
                    )
                )
    return results


def format_csv(results: Iterable[BenchmarkResult]) -> str:
    """Формирует CSV с медианой времени в секундах"""
    output = StringIO(newline="")
    writer = csv.DictWriter(
        output,
        fieldnames=("algorithm", "kind", "size", "repeats", "seed", "median_seconds"),
        lineterminator="\n",
    )
    writer.writeheader()
    for result in results:
        row = asdict(result)
        row["median_seconds"] = f"{result.median_seconds:.9f}"
        writer.writerow(row)
    return output.getvalue()
