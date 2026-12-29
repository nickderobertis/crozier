

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemoryForgottenListForgottenItemScope(enum.StrEnum):
    YOU = "you"
    PROJECT = "project"

    def visit(self, you: typing.Callable[[], T_Result], project: typing.Callable[[], T_Result]) -> T_Result:
        if self is MemoryForgottenListForgottenItemScope.YOU:
            return you()
        if self is MemoryForgottenListForgottenItemScope.PROJECT:
            return project()
