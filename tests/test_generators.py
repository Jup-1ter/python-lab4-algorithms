"""Проверка генераторов наборов данных."""

from itertools import pairwise

import pytest

from src.generators import (
    GENERATORS,
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)


@pytest.mark.parametrize("name", sorted(GENERATORS))
def test_generator_length(name: str) -> None:
    """Каждый генератор возвращает запрошенное кол-во элементов."""
    values = GENERATORS[name](37, 123)
    assert len(values) == 37
    assert all(isinstance(value, int) for value in values)


@pytest.mark.parametrize("name", sorted(GENERATORS))
def test_empty_size(name: str) -> None:
    """Каждый генератор поддерживает нулевое кол-во элементов."""
    assert GENERATORS[name](0, 123) == []


@pytest.mark.parametrize("name", sorted(GENERATORS))
def test_negative_size_raises(name: str) -> None:
    """Каждый генератор не допускает отрицательное кол-во элементов."""
    with pytest.raises(ValueError):
        GENERATORS[name](-1, 123)


@pytest.mark.parametrize("name", sorted(GENERATORS))
def test_seed_is_reproducible(name: str) -> None:
    """Каждый генератор воспроизводим по seed."""
    assert GENERATORS[name](100, 7) == GENERATORS[name](100, 7)


@pytest.mark.parametrize("name", sorted(GENERATORS))
def test_different_seeds_differ(name: str) -> None:
    """Каждый генератор даёт разные результаты для разных сидов."""
    assert GENERATORS[name](100, 1) != GENERATORS[name](100, 2)


def test_sorted_and_reversed_properties() -> None:
    """Генераторы отсортированных данных соблюдают порядок."""
    ascending = generate_sorted(200, 5)
    descending = generate_reversed(200, 5)
    assert all(left <= right for left, right in pairwise(ascending))
    assert all(left >= right for left, right in pairwise(descending))
    assert descending == list(reversed(ascending))


def test_nearly_sorted_keeps_values() -> None:
    """Почти отсортированные данные являются изменёнными отсортированными."""
    nearly = generate_nearly_sorted(200, 5)
    reference = generate_sorted(200, 5)
    assert sorted(nearly) == reference
    assert any(left > right for left, right in pairwise(nearly))


def test_duplicates_use_small_pool() -> None:
    """Генератор данных с большим кол-вом дубликатов использует малый набор различных значений."""
    values = generate_duplicates(500, 5)
    assert len(set(values)) <= 5
    assert len(values) == 500


@pytest.mark.parametrize("name", sorted(GENERATORS))
def test_invalid_seed_raises(name: str) -> None:
    """У каждого генератора нечисловой seed вызывает TypeError."""
    with pytest.raises(TypeError):
        GENERATORS[name](10, "seed")  # type: ignore[arg-type]


def test_invalid_bounds_raise() -> None:
    """Передача инвертированных границ вызывает ValueError."""
    with pytest.raises(ValueError, match="low должно быть не больше high"):
        generate_random(10, 1, low=10, high=-10)
