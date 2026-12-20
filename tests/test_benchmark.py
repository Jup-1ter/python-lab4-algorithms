"""Тесты бенчмарка и CLI."""

from pathlib import Path

import pytest

from src.benchmark import format_markdown, run_benchmark
from src.main import main


def test_run_benchmark_covers_all_cases() -> None:
    """Проверка присутствия в результатах всех алгоритмов и наборов данных."""
    results = run_benchmark(sizes=[20], repeats=2, seed=1)
    assert len(results) == 17
    assert {result.dataset for result in results} == {
        "random",
        "sorted",
        "reversed",
        "nearly_sorted",
        "duplicates",
    }
    assert all(result.mean_seconds >= 0 for result in results)
    assert all(result.size == 20 for result in results)
    assert all(
        result.dataset == "random"
        for result in results
        if result.algorithm.startswith("gcd")
    )


def test_report_is_markdown() -> None:
    """Проверка наличия в отчёте таблицы и итогов сложности."""
    results = run_benchmark(sizes=[10, 20], repeats=2, seed=1)
    report = format_markdown(results, repeats=2, seed=1)
    assert report.startswith("# Отчёт бенчмарка")
    assert "| Алгоритм | Набор данных | n |" in report
    assert "## Наблюдаемый рост на случайных данных" in report
    assert "O(n log n)" in report
    assert report.endswith("\n")


def test_empty_sizes_rejected() -> None:
    """Проверка недопустимости пустого списка размеров данных."""
    with pytest.raises(ValueError, match="должно быть непустым"):
        run_benchmark(sizes=[], repeats=2)


def test_non_positive_size_rejected() -> None:
    """Проверка недопустимости неположительных размеров данных."""
    with pytest.raises(ValueError, match="должен быть положителен"):
        run_benchmark(sizes=[0], repeats=2)


def test_non_positive_repeats_rejected() -> None:
    """Проверка недопустимости неположительных количеств повторов."""
    with pytest.raises(ValueError, match="repeats должно быть положительным"):
        run_benchmark(sizes=[10], repeats=0)


def test_main_writes_report(tmp_path: Path) -> None:
    """Проверка, что CLI записывает отчёт в указанный файл."""
    output = tmp_path / "report.md"
    exit_code = main(
        ["--sizes", "10", "20", "--repeats", "2", "--output", str(output)]
    )
    assert exit_code == 0
    assert output.exists()
    assert "# Отчёт бенчмарка" in output.read_text(encoding="utf-8")
