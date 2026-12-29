

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class MemoryAddScope(enum.StrEnum):
    YOU = "you"
    PROJECT = "project"

    def visit(self, you: typing.Callable[[], T_Result], project: typing.Callable[[], T_Result]) -> T_Result:
        if self is MemoryAddScope.YOU:
            return you()
        if self is MemoryAddScope.PROJECT:
            return project()
