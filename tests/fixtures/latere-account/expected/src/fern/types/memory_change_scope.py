

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemoryChangeScope(enum.StrEnum):
    """
    Where to move the memory.
    """

    YOU = "you"
    PROJECT = "project"

    def visit(self, you: typing.Callable[[], T_Result], project: typing.Callable[[], T_Result]) -> T_Result:
        if self is MemoryChangeScope.YOU:
            return you()
        if self is MemoryChangeScope.PROJECT:
            return project()
