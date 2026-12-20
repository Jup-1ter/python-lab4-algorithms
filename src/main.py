"""Точка входа CLI: запуск бенчмарка и запись Markdown-отчёта."""

import argparse
from collections.abc import Sequence
from pathlib import Path

from src.benchmark import format_markdown, run_benchmark
from src.constants import BENCHMARK_REPEATS, BENCHMARK_SIZES, DEFAULT_SEED


def _build_parser() -> argparse.ArgumentParser:
    """Создаёт парсер аргументов CLI."""
    parser = argparse.ArgumentParser(
        prog="python -m src",
        description="Выполняет бенчмарк алгоритмов и записывает результат в Markdown-отчёт.",
    )
    parser.add_argument(
        "--sizes",
        nargs="+",
        type=int,
        default=list(BENCHMARK_SIZES),
        help="размеры входных данных для бенчмарков (default: %(default)s)",
    )
    parser.add_argument(
        "--repeats",
        type=int,
        default=BENCHMARK_REPEATS,
        help="количество замеров для каждого бенчмарка (default: %(default)s)",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=DEFAULT_SEED,
        help="seed наборов данных (default: %(default)s)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="вывод в указанный файл вместо stdout",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Запускает бенчмарк алгоритмов и производит отчёт."""
    args = _build_parser().parse_args(argv)
    results = run_benchmark(
        sizes=args.sizes,
        repeats=args.repeats,
        seed=args.seed,
    )
    report = format_markdown(results, repeats=args.repeats, seed=args.seed)
    if args.output is None:
        print(report, end="")
    else:
        args.output.write_text(report, encoding="utf-8")
        print(f"Отчёт записан в {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
