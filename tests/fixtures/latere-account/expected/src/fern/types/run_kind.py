

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunKind(enum.StrEnum):
    """
    What the run changes.
    """

    MEMORY = "memory"

    def visit(self, memory: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunKind.MEMORY:
            return memory()
