"""Внешняя сортировка файлов с целыми числами"""

from collections.abc import Iterable
from heapq import merge
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

from algolab.sorting import merge_sort


def _write_numbers(path: Path, numbers: Iterable[int]) -> None:
    with path.open("w", encoding="utf-8") as stream:
        for number in numbers:
            stream.write(f"{number}\n")


def external_sort(
    source: str | Path, destination: str | Path, *, chunk_size: int = 1000
) -> None:
    """Сортирует файл, держа в памяти только часть чисел"""
    if type(chunk_size) is not int or chunk_size <= 0:
        raise ValueError("chunk_size must be a positive integer")

    with TemporaryDirectory() as directory:
        root = Path(directory)
        chunks: list[Path] = []
        batch: list[int] = []
        with Path(source).open(encoding="utf-8") as stream:
            for line in stream:
                batch.append(int(line))
                if len(batch) == chunk_size:
                    path = root / f"chunk-{len(chunks)}.txt"
                    _write_numbers(path, merge_sort(batch))
                    chunks.append(path)
                    batch.clear()
        if batch or not chunks:
            path = root / f"chunk-{len(chunks)}.txt"
            _write_numbers(path, merge_sort(batch))
            chunks.append(path)
            batch.clear()

        round_number = 0
        while len(chunks) > 1:
            merged: list[Path] = []
            for i in range(0, len(chunks) - 1, 2):
                path = root / f"merged-{round_number}-{i}.txt"
                with (
                    chunks[i].open(encoding="utf-8") as left,
                    chunks[i + 1].open(encoding="utf-8") as right,
                ):
                    _write_numbers(path, merge(map(int, left), map(int, right)))
                chunks[i].unlink()
                chunks[i + 1].unlink()
                merged.append(path)
            if len(chunks) % 2:
                merged.append(chunks[-1])
            chunks = merged
            round_number += 1
        copyfile(chunks[0], destination)
