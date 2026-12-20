"""Структура данных стек (LIFO)."""

from collections.abc import Iterable

from src.errors import StackEmptyError


class Stack[T]:
    """Реализация структуры стека (LIFO)."""

    def __init__(self, items: Iterable[T] | None = None) -> None:
        """Создаёт стек с переданными элементами."""
        self._items: list[T] = [] if items is None else list(items)

    def push(self, item: T) -> None:
        """Помещает элемент на вршину стека."""
        self._items.append(item)

    def pop(self) -> T:
        """Извлекает (возвращает и удаляет) элемент с вершины стека."""
        if not self._items:
            raise StackEmptyError("pop на пустом стеке")
        return self._items.pop()

    def peek(self) -> T:
        """Возвращает элемент с вершины стека (без удаления)."""
        if not self._items:
            raise StackEmptyError("peek на пустом стеке")
        return self._items[-1]

    def __len__(self) -> int:
        """Возвращает количество элементов в стеке."""
        return len(self._items)

    def __bool__(self) -> bool:
        """Проверяет, есть ли в стеке элементы."""
        return bool(self._items)
