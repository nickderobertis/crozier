

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutProgramsProgramIdProgressionsConfigIdRequestXAdmin(enum.StrEnum):
    TRUE = "true"

    def visit(self, true: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutProgramsProgramIdProgressionsConfigIdRequestXAdmin.TRUE:
            return true()
