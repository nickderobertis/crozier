

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NotImplementedMessage(enum.StrEnum):
    NOT_IMPLEMENTED = "Not implemented"

    def visit(self, not_implemented: typing.Callable[[], T_Result]) -> T_Result:
        if self is NotImplementedMessage.NOT_IMPLEMENTED:
            return not_implemented()
