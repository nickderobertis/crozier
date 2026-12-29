

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddActionReplyRequestConfigType(enum.StrEnum):
    REPLY = "reply"

    def visit(self, reply: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddActionReplyRequestConfigType.REPLY:
            return reply()
