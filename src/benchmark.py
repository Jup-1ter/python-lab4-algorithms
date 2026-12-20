"""Проведение бенчмарков алгоритмов и формирование Markdown-отчёта."""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from itertools import pairwise
from math import log
from statistics import fmean
from time import perf_counter

from src.constants import (
    BENCHMARK_REPEATS,
    BENCHMARK_SIZES,
    DEFAULT_SEED,
    INSERTION_SORT_MAX_BENCHMARK_SIZE,
)
from src.gcd import gcd_iterative, gcd_recursive
from src.generators import GENERATORS
from src.quickselect import quickselect
from src.sorting import insertion_sort, merge_sort


@dataclass(frozen=True)
class Algorithm:
    """Датакласс, описывающий тестируемый алгоритм."""

    name: str
    expected_complexity: str
    workload: Callable[[list[int]], object]
    max_size: int | None = None
    datasets: frozenset[str] = frozenset(GENERATORS)


@dataclass(frozen=True)
class BenchmarkResult:
    """Датакласс, описывающий результаты одного бенчмарка."""

    algorithm: str
    dataset: str
    size: int
    mean_seconds: float
    expected_complexity: str


def _select_median(values: list[int]) -> int:
    """Возвращает медианный элемент через quickselect."""
    return quickselect(values, len(values) // 2 + 1)


def _gcd_sum(workload: Callable[[int, int], int]) -> Callable[[list[int]], int]:
    """Возвращает функцию, находящую сумму НОД всех пар соседей."""

    def run(values: list[int]) -> int:
        return sum(workload(left, right) for left, right in pairwise(values))

    return run


ALGORITHMS: tuple[Algorithm, ...] = (
    Algorithm(
        name="insertion_sort",
        expected_complexity="O(n^2)",
        workload=insertion_sort,
        max_size=INSERTION_SORT_MAX_BENCHMARK_SIZE,
    ),
    Algorithm(
        name="merge_sort",
        expected_complexity="O(n log n)",
        workload=merge_sort,
    ),
    Algorithm(
        name="quickselect",
        expected_complexity="O(n) expected",
        workload=_select_median,
    ),
    Algorithm(
        name="gcd_iterative",
        expected_complexity="O(n log M)",
        workload=_gcd_sum(gcd_iterative),
        datasets=frozenset({"random"}),
    ),
    Algorithm(
        name="gcd_recursive",
        expected_complexity="O(n log M)",
        workload=_gcd_sum(gcd_recursive),
        datasets=frozenset({"random"}),
    ),
)
"""Сравниваемые в бенчмарке алгоритмы."""


def _measure(
    workload: Callable[[list[int]], object],
    data: list[int],
    repeats: int,
) -> float:
    """Измеряет среднее время выполнения workload на независимой копии data."""
    durations: list[float] = []
    for _ in range(repeats):
        working = list(data)
        start = perf_counter()
        workload(working)
        durations.append(perf_counter() - start)
    return fmean(durations)


def run_benchmark(
    sizes: Sequence[int] = BENCHMARK_SIZES,
    repeats: int = BENCHMARK_REPEATS,
    seed: int = DEFAULT_SEED,
) -> list[BenchmarkResult]:
    """Запускает все комбинации алгоритма, набора данных и размера."""
    if not sizes:
        msg = "sizes должно быть непустым"
        raise ValueError(msg)
    if any(size <= 0 for size in sizes):
        msg = "каждый элемент sizes должен быть положителен"
        raise ValueError(msg)
    if repeats < 1:
        msg = f"repeats должно быть положительным, получено {repeats}"
        raise ValueError(msg)
    results: list[BenchmarkResult] = []
    for size in sizes:
        for dataset_name, generator in GENERATORS.items():
            data = generator(size, seed)
            for algorithm in ALGORITHMS:
                if algorithm.max_size is not None and size > algorithm.max_size:
                    continue
                if dataset_name not in algorithm.datasets:
                    continue
                mean_seconds = _measure(algorithm.workload, data, repeats)
                results.append(
                    BenchmarkResult(
                        algorithm=algorithm.name,
                        dataset=dataset_name,
                        size=size,
                        mean_seconds=mean_seconds,
                        expected_complexity=algorithm.expected_complexity,
                    )
                )
    return results


def _growth_summary(results: Sequence[BenchmarkResult]) -> list[str]:
    """Обобщает наблюдаемый рост на случайных данных."""
    lines = [
        "| Алгоритм | Диапазон размеров | Множитель роста | Эмпирический показатель "
        "| Ожидаемая сложность |",
        "|---|---:|---:|---:|---|",
    ]
    for algorithm in ALGORITHMS:
        points = [
            result
            for result in results
            if result.algorithm == algorithm.name and result.dataset == "random"
        ]
        if len(points) < 2:
            continue
        first = min(points, key=lambda result: result.size)
        last = max(points, key=lambda result: result.size)
        if first.mean_seconds <= 0 or last.mean_seconds <= 0 or last.size == first.size:
            continue
        factor = last.mean_seconds / first.mean_seconds
        exponent = log(factor) / log(last.size / first.size)
        lines.append(
            f"| {algorithm.name} | {first.size} -> {last.size} "
            f"| {factor:.1f}x | {exponent:.2f} "
            f"| {algorithm.expected_complexity} |"
        )
    return lines


def format_markdown(
    results: Sequence[BenchmarkResult],
    repeats: int,
    seed: int,
) -> str:
    """Отражает результаты бенчмарка в виде Markdown-отчёта."""
    lines = [
        "# Отчёт бенчмарка",
        "",
        f"Повторов на замер: {repeats}. Seed набора данных: {seed}. "
        "Генереация набора данных и его копирование не включено в измеряемое время.",
        "",
        "| Алгоритм | Набор данных | n | Среднее время, мс | Ожидаемая сложность |",
        "|---|---|---:|---:|---|",
    ]
    for result in results:
        lines.append(
            f"| {result.algorithm} | {result.dataset} | {result.size} "
            f"| {result.mean_seconds * 1_000:.3f} "
            f"| {result.expected_complexity} |"
        )
    lines.extend(
        [
            "",
            "Сортировка вставками не измеряется на наборах данных с размером выше "
            f"{INSERTION_SORT_MAX_BENCHMARK_SIZE} из-за квадратичной сложности.",
            "",
            "НОД измеряется только на случайном наборе данных: его время не зависит "
            "от порядка элементов.",
            "",
            "## Наблюдаемый рост на случайных данных",
            "",
        ]
    )
    lines.extend(_growth_summary(results))
    lines.append("")
    return "\n".join(lines)


__all__ = [
    "ALGORITHMS",
    "Algorithm",
    "BenchmarkResult",
    "format_markdown",
    "run_benchmark",
]
