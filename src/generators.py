"""Воспроизводимые генераторы наборов данных для бенчмарков."""

import random
from collections.abc import Callable

from src.constants import (
    DUPLICATE_DISTINCT_VALUES,
    MAX_VALUE,
    MIN_VALUE,
    NEARLY_SORTED_SWAP_FRACTION,
)
from src.validation import require_int, require_non_negative, require_seed


def _validate_request(size: int, low: int, high: int) -> int:
    """Проверяет размер и границы и возвращает количество элементов."""
    count = require_non_negative(require_int(size, "size"), "size")
    if low > high:
        msg = f"low должно быть не больше high, получено low={low}, high={high}"
        raise ValueError(msg)
    return count


def generate_random(
    size: int,
    seed: int | None = None,
    low: int = MIN_VALUE,
    high: int = MAX_VALUE,
) -> list[int]:
    """Генерирует список равномерно распределённых случайных чисел."""
    count = _validate_request(size, low, high)
    rng = random.Random(require_seed(seed))
    return [rng.randint(low, high) for _ in range(count)]


def generate_sorted(
    size: int,
    seed: int | None = None,
    low: int = MIN_VALUE,
    high: int = MAX_VALUE,
) -> list[int]:
    """Генерирует неубывающий список случайных чисел."""
    count = _validate_request(size, low, high)
    if count == 0:
        return []
    rng = random.Random(require_seed(seed))
    remaining = high - low
    current = low
    values: list[int] = []
    for position in range(count - 1):
        values.append(current)
        step = rng.randint(0, remaining // (count - position - 1))
        current += step
        remaining -= step
    values.append(current)
    return values


def generate_reversed(
    size: int,
    seed: int | None = None,
    low: int = MIN_VALUE,
    high: int = MAX_VALUE,
) -> list[int]:
    """Генерирует невозрастающий список случайных чисел."""
    return generate_sorted(size, seed, low, high)[::-1]


def generate_nearly_sorted(
    size: int,
    seed: int | None = None,
    low: int = MIN_VALUE,
    high: int = MAX_VALUE,
) -> list[int]:
    """Генерирует отсортированный список с несколькими случайно переставленными элементами."""
    values = generate_sorted(size, seed, low, high)
    if len(values) < 2:
        return values
    rng = random.Random(require_seed(seed))
    swaps = max(1, int(len(values) * NEARLY_SORTED_SWAP_FRACTION))
    for _ in range(swaps):
        first = rng.randrange(len(values) - 1)
        values[first], values[first + 1] = values[first + 1], values[first]
    return values


def generate_duplicates(
    size: int,
    seed: int | None = None,
    low: int = MIN_VALUE,
    high: int = MAX_VALUE,
    distinct_values: int = DUPLICATE_DISTINCT_VALUES,
) -> list[int]:
    """Генерирует список, состоящий из малого количества различающихся значений."""
    count = _validate_request(size, low, high)
    pool_size = require_int(distinct_values, "distinct_values")
    if pool_size < 1:
        msg = f"distinct_values должно быть положительным, получено {pool_size}"
        raise ValueError(msg)
    if high - low + 1 < pool_size:
        msg = "диапазон значений слишком мал для distinct_values"
        raise ValueError(msg)
    if count == 0:
        return []
    rng = random.Random(require_seed(seed))
    pool = rng.sample(range(low, high + 1), pool_size)
    return [rng.choice(pool) for _ in range(count)]


Generator = Callable[[int, int | None], list[int]]

GENERATORS: dict[str, Generator] = {
    "random": generate_random,
    "sorted": generate_sorted,
    "reversed": generate_reversed,
    "nearly_sorted": generate_nearly_sorted,
    "duplicates": generate_duplicates,
}
"""Реестр генераторов, используемых в бенчмарках."""
