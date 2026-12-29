

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunScope(enum.StrEnum):
    YOU = "you"
    PROJECT = "project"

    def visit(self, you: typing.Callable[[], T_Result], project: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunScope.YOU:
            return you()
        if self is RunScope.PROJECT:
            return project()
