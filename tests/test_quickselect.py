"""Тесты quickselect."""

import pytest

from src.quickselect import quickselect


def test_returns_order_statistics() -> None:
    """Минимум, медиана и максимум находятся правильно."""
    values = [7, 1, 9, 3, 5]
    assert quickselect(values, 1) == 1
    assert quickselect(values, 3) == 5
    assert quickselect(values, 5) == 9


@pytest.mark.parametrize(
    "values",
    [
        [4],
        [2, 2, 2],
        [-5, -1, -3],
        [0, -1, 1, 0],
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
    ],
)
def test_every_rank_matches_reference(values: list[int]) -> None:
    """Результат с рангом i соответствует элементу с индексом i в отсортированном списке."""
    expected = sorted(values)
    for rank, value in enumerate(expected, start=1):
        assert quickselect(values, rank) == value


def test_duplicate_heavy_input() -> None:
    """Проверка на списке с большим кол-вом дубликатов."""
    values = [index % 5 - 2 for index in range(200)]
    expected = sorted(values)
    for rank in range(1, len(values) + 1):
        assert quickselect(values, rank) == expected[rank - 1]


def test_input_is_not_modified() -> None:
    """Вызов quickselect не меняет переданный список."""
    values = [5, 2, 9, 1]
    original = list(values)
    assert quickselect(values, 2) == 2
    assert values == original


def test_empty_input_raises() -> None:
    """Пустые входные данные недопустимы."""
    with pytest.raises(ValueError, match="хотя бы 1"):
        quickselect([], 1)


@pytest.mark.parametrize("rank", [0, -1, 6])
def test_out_of_range_rank_raises(rank: int) -> None:
    """Ранг вне допустимого диапазона вызывает ValueError."""
    with pytest.raises(ValueError, match=r"k должно быть на отрезке"):
        quickselect([1, 2, 3, 4, 5], rank)


def test_non_integer_element_raises() -> None:
    """Нечисловые элементы вызывают TypeError."""
    with pytest.raises(TypeError):
        quickselect([1, "2", 3], 1)  # type: ignore[list-item]


def test_non_integer_rank_raises() -> None:
    """Нечисловой ранг вызывает TypeError."""
    with pytest.raises(TypeError):
        quickselect([1, 2, 3], "1")  # type: ignore[arg-type]
