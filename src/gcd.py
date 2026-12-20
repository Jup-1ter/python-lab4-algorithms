"""Итеративная и рекурсивная реализации алгоритма Евклида."""

from src.validation import require_int


def gcd_iterative(a: int, b: int) -> int:
    """Итеративная реализация алгоритма Евклида."""
    left = abs(require_int(a, "a"))
    right = abs(require_int(b, "b"))
    while right:
        left, right = right, left % right
    return left


def gcd_recursive(a: int, b: int) -> int:
    """Рекурсивная реализация алгоритма Евклида."""
    left = abs(require_int(a, "a"))
    right = abs(require_int(b, "b"))
    if right == 0:
        return left
    return gcd_recursive(right, left % right)
