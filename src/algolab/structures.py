"""Стек на основе списка"""


class EmptyStackError(IndexError):
    """Попытка извлечь или посмотреть элемент пустого стека"""


class Stack[T]:
    """Стек с порядком LIFO"""

    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if not self:
            raise EmptyStackError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> T:
        if not self:
            raise EmptyStackError("peek at empty stack")
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return bool(self._items)
