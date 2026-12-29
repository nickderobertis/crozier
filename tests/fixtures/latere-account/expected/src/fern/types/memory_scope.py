

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemoryScope(enum.StrEnum):
    """
    Whose memory it is: the person's own, which every conversation in their personal context reads, or a project's, which only that project's conversations read.
    """

    YOU = "you"
    PROJECT = "project"

    def visit(self, you: typing.Callable[[], T_Result], project: typing.Callable[[], T_Result]) -> T_Result:
        if self is MemoryScope.YOU:
            return you()
        if self is MemoryScope.PROJECT:
            return project()
