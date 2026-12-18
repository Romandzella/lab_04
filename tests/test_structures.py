"""Тесты стека"""

import pytest

from algolab.structures import EmptyStackError, Stack


def test_stack_operations() -> None:
    stack = Stack[int]()
    assert not stack and len(stack) == 0
    stack.push(1)
    stack.push(2)
    stack.push(2)
    assert stack and len(stack) == 3
    assert stack.peek() == 2
    assert len(stack) == 3
    assert [stack.pop(), stack.pop(), stack.pop()] == [2, 2, 1]
    assert not stack and len(stack) == 0


def test_empty_stack_and_independence() -> None:
    stack = Stack[str]()
    other = Stack[str]()
    with pytest.raises(EmptyStackError):
        stack.pop()
    with pytest.raises(EmptyStackError):
        stack.peek()
    stack.push("hello")
    assert not other
    assert stack.pop() == "hello"
    with pytest.raises(EmptyStackError):
        stack.pop()
