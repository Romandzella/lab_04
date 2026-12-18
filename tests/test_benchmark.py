"""Проверки методики benchmark и консольного интерфейса"""

import csv
import io
import os
import subprocess
import sys
from pathlib import Path

import pytest

import algolab.benchmark as bench
from algolab.datasets import DatasetKind


def test_benchmark_independent_inputs_and_timer(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    events = []
    inputs = []
    originals = []
    ticks = iter(range(1000))

    def generate(size: int, kind: str, *, seed: int) -> list[int]:
        assert seed == 42
        events.append("generate")
        original = list(range(size))
        originals.append(original)
        return original

    def timer() -> float:
        events.append("clock")
        return next(ticks)

    def sort(data: list[int]) -> list[int]:
        events.append("sort")
        assert data == [0, 1, 2]
        inputs.append(data)
        data.append(100)
        return data

    monkeypatch.setattr(bench, "generate_dataset", generate)
    monkeypatch.setattr(bench, "perf_counter", timer)
    monkeypatch.setattr(bench, "SORTS", {"first": sort, "second": sort})
    results = bench.benchmark([3], repeats=5)
    assert len(results) == 2 * len(DatasetKind)
    assert len({id(data) for data in inputs}) == len(inputs)
    assert all(original == [0, 1, 2] for original in originals)
    assert events == (["generate"] + ["clock", "sort", "clock"] * 10) * len(DatasetKind)
    assert all(result.median_seconds == 1 for result in results)

    rows = list(csv.DictReader(io.StringIO(bench.format_csv(results))))
    assert rows[0]["median_seconds"] == "1.000000000"
    assert rows[0]["repeats"] == "5"
    assert {row["kind"] for row in rows} == set(DatasetKind)
    with pytest.raises(ValueError):
        bench.benchmark([3], repeats=4)


def run_cli(directory: Path, *args: str) -> subprocess.CompletedProcess[str]:
    src = Path(__file__).resolve().parents[1] / "src"
    return subprocess.run(
        [sys.executable, "-m", "algolab", *args],
        cwd=directory,
        env={**os.environ, "PYTHONPATH": str(src), "PYTHONIOENCODING": "utf-8"},
        capture_output=True,
        encoding="utf-8",
        check=False,
        timeout=10,
    )


def test_benchmark_cli(tmp_path: Path) -> None:
    help_result = run_cli(tmp_path, "--help")
    assert help_result.returncode == 0 and "benchmark" in help_result.stdout
    result = run_cli(
        tmp_path, "benchmark", "--sizes", "3", "6", "--output", "report.csv"
    )
    assert result.returncode == 0 and result.stdout == result.stderr == ""
    with (tmp_path / "report.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 20
    assert {row["algorithm"] for row in rows} == {"bubble", "merge"}
    assert {row["size"] for row in rows} == {"3", "6"}
    assert {row["repeats"] for row in rows} == {"5"}

    result = run_cli(tmp_path, "benchmark", "--sizes", "2")
    assert result.returncode == 0 and result.stderr == ""
    assert len(list(csv.DictReader(io.StringIO(result.stdout)))) == 10
    bad = run_cli(tmp_path, "benchmark", "--repeats", "4")
    assert bad.returncode == 2 and not bad.stdout and "at least 5" in bad.stderr
