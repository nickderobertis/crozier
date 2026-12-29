

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddActionSendRequestConfigType(enum.StrEnum):
    SEND = "send"

    def visit(self, send: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddActionSendRequestConfigType.SEND:
            return send()
