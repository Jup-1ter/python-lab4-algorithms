"""Проверки типов и значений аргументов."""

from collections.abc import Sequence


def require_int(value: object, name: str) -> int:
    """Возвращает value, если оно является int, но не bool, иначе вызывает TypeError."""
    if isinstance(value, bool) or not isinstance(value, int):
        msg = f"{name} должно быть числом, получено {type(value).__name__}"
        raise TypeError(msg)
    return value


def require_int_sequence(values: Sequence[object]) -> list[int]:
    """Возвращает список, являющийся копией values, если все элементы имеют тип int."""
    if isinstance(values, str | bytes):
        msg = f"values должно быть последовательностью чисел, получено {type(values).__name__}"
        raise TypeError(msg)
    result: list[int] = []
    for index, item in enumerate(values):
        result.append(require_int(item, f"values[{index}]"))
    return result


def require_non_negative(value: int, name: str) -> int:
    """Возвращает value, если оно неотрицательно, иначе вызывает ValueError."""
    if value < 0:
        msg = f"{name} должно быть неотрицательно, получено {value}"
        raise ValueError(msg)
    return value


def require_seed(seed: object) -> int | None:
    """Возвращает seed, если seed None или int, иначе вызывает TypeError."""
    if seed is None:
        return None
    return require_int(seed, "seed")
