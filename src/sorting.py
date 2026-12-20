"""Сортировки вставками и слиянием."""

from collections.abc import Sequence

from src.validation import require_int_sequence


def insertion_sort(values: Sequence[int]) -> list[int]:
    """Возвращает новый список с отсортированными в порядке возрастания значениями."""
    result = require_int_sequence(values)
    for index in range(1, len(result)):
        current = result[index]
        position = index - 1
        while position >= 0 and result[position] > current:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = current
    return result


def merge_sort(values: Sequence[int]) -> list[int]:
    """Возвращает новый список с остортированными в порядке возрастания значениями."""
    result = require_int_sequence(values)
    return _merge_sort(result)


def _merge_sort(values: list[int]) -> list[int]:
    """Рекурсивно сортирует список чисел."""
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    return _merge(_merge_sort(values[:middle]), _merge_sort(values[middle:]))


def _merge(left: list[int], right: list[int]) -> list[int]:
    """Объединяет два отсортированных списка в один."""
    merged: list[int] = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged
