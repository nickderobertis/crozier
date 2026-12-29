

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OutputMessageType(enum.StrEnum):
    MESSAGE = "message"

    def visit(self, message: typing.Callable[[], T_Result]) -> T_Result:
        if self is OutputMessageType.MESSAGE:
            return message()
