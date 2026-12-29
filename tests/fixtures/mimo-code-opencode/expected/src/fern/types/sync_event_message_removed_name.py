

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventMessageRemovedName(enum.StrEnum):
    MESSAGE_REMOVED1 = "message.removed.1"

    def visit(self, message_removed1: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventMessageRemovedName.MESSAGE_REMOVED1:
            return message_removed1()
