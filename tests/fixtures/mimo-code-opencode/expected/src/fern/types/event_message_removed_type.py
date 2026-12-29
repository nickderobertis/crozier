

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMessageRemovedType(enum.StrEnum):
    MESSAGE_REMOVED = "message.removed"

    def visit(self, message_removed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMessageRemovedType.MESSAGE_REMOVED:
            return message_removed()
