"""Консольный запуск benchmark"""

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from algolab.benchmark import benchmark, format_csv


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="algolab", description="Алгоритмы и benchmark"
    )
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("benchmark", help="Сравнить сортировки")
    command.add_argument("--sizes", nargs="+", type=int, default=[100, 1000, 10000])
    command.add_argument("--repeats", type=int, default=5)
    command.add_argument("--seed", type=int, default=42)
    command.add_argument("--output", type=Path, help="CSV-файл вместо stdout")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = create_parser().parse_args(argv)
    try:
        if any(size < 0 for size in args.sizes):
            raise ValueError("sizes must be nonnegative")
        report = format_csv(benchmark(args.sizes, repeats=args.repeats, seed=args.seed))
        if args.output is None:
            print(report, end="")
        else:
            args.output.write_text(report, encoding="utf-8", newline="")
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0
