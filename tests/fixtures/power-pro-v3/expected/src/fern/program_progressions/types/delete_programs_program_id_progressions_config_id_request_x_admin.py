

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DeleteProgramsProgramIdProgressionsConfigIdRequestXAdmin(enum.StrEnum):
    TRUE = "true"

    def visit(self, true: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeleteProgramsProgramIdProgressionsConfigIdRequestXAdmin.TRUE:
            return true()
