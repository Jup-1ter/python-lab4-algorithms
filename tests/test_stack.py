"""Тесты для структуры данных Stack."""

import pytest

from src.errors import StackEmptyError
from src.stack import Stack


def test_lifo_order() -> None:
    """Проверка логики LIFO."""
    stack: Stack[int] = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    assert stack.pop() == 3
    assert stack.pop() == 2
    assert stack.pop() == 1


def test_peek_does_not_remove() -> None:
    """Вызов peek возвращает верхний элемент и оставляет его."""
    stack: Stack[int] = Stack()
    stack.push(1)
    stack.push(2)
    assert stack.peek() == 2
    assert len(stack) == 2
    assert stack.pop() == 2


def test_len_and_bool() -> None:
    """Проверка корректности и согласованности __len__ и __bool__."""
    stack: Stack[int] = Stack()
    assert len(stack) == 0
    assert not stack
    stack.push(0)
    assert len(stack) == 1
    assert stack
    stack.pop()
    assert len(stack) == 0
    assert not stack


def test_constructor_order() -> None:
    """Порядок элементов в конструкторе аналогичен порядку вставки."""
    stack: Stack[int] = Stack([1, 2, 3])
    assert stack.peek() == 3
    assert len(stack) == 3


def test_pop_empty_raises() -> None:
    """Вызов pop на путом Stack вызывает StackEmptyError."""
    stack: Stack[int] = Stack()
    with pytest.raises(StackEmptyError):
        stack.pop()


def test_peek_empty_raises() -> None:
    """Вызов peek на пустом Stack вызывает StackEmptyError."""
    stack: Stack[int] = Stack()
    with pytest.raises(StackEmptyError):
        stack.peek()


def test_empty_error_is_index_error() -> None:
    """StackEmptyError является подклассом IndexError."""
    assert issubclass(StackEmptyError, IndexError)
