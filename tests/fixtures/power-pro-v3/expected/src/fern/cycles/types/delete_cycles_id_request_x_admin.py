

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DeleteCyclesIdRequestXAdmin(enum.StrEnum):
    TRUE = "true"

    def visit(self, true: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeleteCyclesIdRequestXAdmin.TRUE:
            return true()
