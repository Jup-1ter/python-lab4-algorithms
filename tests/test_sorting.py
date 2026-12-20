"""Тесты для сортировок вставками и слиянием."""

import random
from collections.abc import Callable, Sequence

import pytest

from src.sorting import insertion_sort, merge_sort

SortFunction = Callable[[Sequence[int]], list[int]]


@pytest.mark.parametrize(
    "values",
    [
        [],
        [7],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, 1, 2, 3, 1],
        [-5, 0, -10, 3, -1],
        [0, 0, 0, 1],
    ],
)
def test_sorts_expected_inputs(values: list[int]) -> None:
    """Функции сортировки корректно работают с разными данными."""
    expected = sorted(values)
    assert insertion_sort(values) == expected
    assert merge_sort(values) == expected


def test_random_data_matches_builtin_sort() -> None:
    """Оба алгоритма сортируют случайные данные так же, как встроенная сортировка."""
    rng = random.Random(1234)
    values = [rng.randint(-500, 500) for _ in range(500)]
    expected = sorted(values)
    assert insertion_sort(values) == expected
    assert merge_sort(values) == expected


@pytest.mark.parametrize("algorithm", [insertion_sort, merge_sort])
def test_input_is_not_modified(algorithm: SortFunction) -> None:
    """Сортировка возвращает новый список, не меняя исходный."""
    values = [4, 1, 3, 2]
    original = list(values)
    result = algorithm(values)
    assert result == [1, 2, 3, 4]
    assert values == original
    assert result is not values


@pytest.mark.parametrize("algorithm", [insertion_sort, merge_sort])
def test_rejects_non_integer_elements(algorithm: SortFunction) -> None:
    """Нечисловые элементы вызывают TypeError."""
    with pytest.raises(TypeError):
        algorithm([1, "2", 3])  # type: ignore[list-item]


@pytest.mark.parametrize("algorithm", [insertion_sort, merge_sort])
def test_rejects_string_input(algorithm: SortFunction) -> None:
    """Передача строки вызывает TypeError вместо сортировки по символам."""
    with pytest.raises(TypeError):
        algorithm("abc")  # type: ignore[arg-type]
