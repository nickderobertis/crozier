

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddActionReplyAllRequestConfigType(enum.StrEnum):
    REPLY_ALL = "replyAll"

    def visit(self, reply_all: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddActionReplyAllRequestConfigType.REPLY_ALL:
            return reply_all()
