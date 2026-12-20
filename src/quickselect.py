"""Поиск k-го наименьшего элемента алгоритмом quickselect."""

import random
from collections.abc import Sequence

from src.validation import require_int, require_int_sequence


def quickselect(values: Sequence[int], k: int) -> int:
    """Возвращает k-й наименьший элемент последовательности values."""
    data = require_int_sequence(values)
    rank = require_int(k, "k")
    if not data:
        msg = "для поиска в values должен быть хотя бы 1 элемент"
        raise ValueError(msg)
    if rank < 1 or rank > len(data):
        msg = f"k должно быть на отрезке [1, {len(data)}], получено {rank}"
        raise ValueError(msg)
    target = rank - 1
    left = 0
    right = len(data) - 1
    while True:
        pivot = data[random.randrange(left, right + 1)]
        lower = left
        index = left
        upper = right
        while index <= upper:
            if data[index] < pivot:
                data[lower], data[index] = data[index], data[lower]
                lower += 1
                index += 1
            elif data[index] > pivot:
                data[index], data[upper] = data[upper], data[index]
                upper -= 1
            else:
                index += 1
        if target < lower:
            right = lower - 1
        elif target > upper:
            left = upper + 1
        else:
            return pivot
