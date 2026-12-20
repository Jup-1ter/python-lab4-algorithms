"""Проверка итеративной и рекурсивной реализаций поиска НОД."""

from collections.abc import Callable

import pytest

from src.gcd import gcd_iterative, gcd_recursive


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (48, 18, 6),
        (18, 48, 6),
        (0, 5, 5),
        (5, 0, 5),
        (0, 0, 0),
        (-48, 18, 6),
        (48, -18, 6),
        (-48, -18, 6),
        (17, 13, 1),
        (2**100, 2**60, 2**60),
    ],
)
def test_both_implementations(a: int, b: int, expected: int) -> None:
    """Проверка правильности и одинаковости ответов обоих реализаций на корректных данных."""
    assert gcd_iterative(a, b) == expected
    assert gcd_recursive(a, b) == expected


@pytest.mark.parametrize("function", [gcd_iterative, gcd_recursive])
@pytest.mark.parametrize("invalid", ["12", 1.5, None, True])
def test_rejects_invalid_input(
    function: Callable[[int, int], int], invalid: object
) -> None:
    """Обе реализации вызывают TypeError при некорректном первом или втором аргументе."""
    with pytest.raises(TypeError):
        function(invalid, 5)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        function(5, invalid)  # type: ignore[arg-type]
